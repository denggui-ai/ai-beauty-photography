#!/usr/bin/env python3
"""Validate and check a beauty-campaign manifest (campaign.json).

Usage:
  python3 campaign.py ad-exact-text brief.json  # field changes and complete ad JSON
  python3 campaign.py validate campaign.json   # plan checks, before generating
  python3 campaign.py plan     campaign.json   # user-facing table for a chosen direction
  python3 campaign.py check    campaign.json --shot S01   # after saving this image
  python3 campaign.py summary  campaign.json   # status table for the report

Standard library only. Pillow (full decode) and a local OCR engine
(rapidocr-onnxruntime) are used when installed.
No network access. Exit code: 0 clean, 1 warnings or flags, 2 errors.
"""
import argparse
import copy
import difflib
import html
import json
import math
import os
import platform
import re
import struct
import sys
import tempfile
import unicodedata
from datetime import datetime, timezone
from functools import lru_cache
from importlib import metadata
from pathlib import Path

MODES = {"photography", "ad_concept"}
GRADES = {"commercial-grade", "close", "not usable", None}
STATUS_KEYS = ["generated", "file_verified", "visually_reviewed", "task_qc_pass", "user_selected"]
RATIO_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)\s*$")
RATIO_TOLERANCE = 0.02  # 2% relative difference between requested and actual W/H
PHOTO_MIN_CONFIDENCE = 0.70
FACE_RE = re.compile(r"\b(face|cheek|chin|jaw)\b|脸|颊|下巴", re.I)


# ---------- helpers ----------

def save(path, data, original):
    d = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        with open(path, "rb") as f:
            if f.read() != original:
                raise ValueError("manifest changed during the check; reload the current plan")
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def parse_ratio(text):
    m = RATIO_RE.match(str(text or ""))
    if not m:
        return None
    w, h = float(m.group(1)), float(m.group(2))
    if not (math.isfinite(w) and math.isfinite(h) and w > 0 and h > 0):
        return None
    value = w / h
    return value if math.isfinite(value) and value > 0 else None


def norm_phrase(text):
    return re.sub(r"\s+", " ", str(text or "").strip().lower())


def norm_text(text):
    """Casefold and keep only letters, digits and CJK, for OCR matching."""
    text = unicodedata.normalize("NFKC", str(text)).casefold()
    return "".join(ch for ch in text if ch.isalnum())


APPROX_MIN = 0.75  # similarity at which a near miss is reported as "approximate"


def match_required(req, joined):
    """Reserve exact for literal OCR text. All other matches require visual review."""
    if req and req in joined:
        return "exact", 1.0, req
    req, joined = norm_text(req), norm_text(joined)
    if not req or not joined:
        return "not_found", 0.0, ""
    if req in joined:
        return "approximate", 1.0, req
    best, best_read = 0.0, ""
    n = len(req)
    for size in {max(1, n - 1), n, n + 1}:
        for i in range(0, max(1, len(joined) - size + 1)):
            window = joined[i:i + size]
            score = difflib.SequenceMatcher(None, req, window).ratio()
            if score > best:
                best, best_read = score, window
    one_of_three = (n == len(best_read) == 3 and
                    sum(a != b for a, b in zip(req, best_read)) == 1)
    result = "approximate" if best >= APPROX_MIN or one_of_three else "not_found"
    return result, round(best, 2), best_read


# ---------- image reading ----------

def header_size(path):
    """Width and height from PNG, JPEG, WebP or GIF headers, without Pillow."""
    with open(path, "rb") as f:
        head = f.read(32)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", head[16:24])
        if head[:6] in (b"GIF87a", b"GIF89a"):
            return struct.unpack("<HH", head[6:10])
        if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
            kind = head[12:16]
            f.seek(20)
            body = f.read(10)
            if kind == b"VP8X":
                w = int.from_bytes(body[4:7], "little") + 1
                h = int.from_bytes(body[7:10], "little") + 1
                return w, h
            if kind == b"VP8 ":
                return (struct.unpack("<H", body[6:8])[0] & 0x3FFF,
                        struct.unpack("<H", body[8:10])[0] & 0x3FFF)
            if kind == b"VP8L":
                b = body[1:5]
                w = 1 + (((b[1] & 0x3F) << 8) | b[0])
                h = 1 + (((b[3] & 0xF) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
                return w, h
        if head[:2] == b"\xff\xd8":
            f.seek(2)
            while True:
                marker = f.read(2)
                if len(marker) < 2 or marker[0] != 0xFF:
                    return None
                if marker[1] in (0xD8, 0x01) or 0xD0 <= marker[1] <= 0xD7:
                    continue
                seg_len = struct.unpack(">H", f.read(2))[0]
                if seg_len < 2:
                    return None
                if marker[1] in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                                 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    f.read(1)
                    h, w = struct.unpack(">HH", f.read(4))
                    return w, h
                f.seek(seg_len - 2, 1)
    return None


def read_image(path):
    """Return (decodes, width, height, note). decodes is True, False or 'header_only'."""
    try:
        from PIL import Image  # optional
    except ImportError:
        Image = None
    if Image is not None:
        try:
            with Image.open(path) as im:
                im.load()
                return True, im.width, im.height, ""
        except Exception as e:  # any decode failure
            return False, None, None, f"decode failed: {e.__class__.__name__}"
    try:
        size = header_size(path)
    except (OSError, ValueError, IndexError, struct.error) as e:
        return False, None, None, f"read failed: {type(e).__name__}"
    if not size or not all(size):
        return False, None, None, "unrecognised image header"
    return "header_only", size[0], size[1], "Pillow not installed; header read only"


# ---------- OCR ----------

_OCR = None


def ocr_engine():
    """Pick the local OCR engine once: rapidocr if installed, else None.

    The proposal's reviewer reported text in 21 of 30 text-free images with
    tesseract. This checker uses the local RapidOCR engine.
    """
    global _OCR
    if _OCR is not None:
        return _OCR
    try:
        from rapidocr_onnxruntime import RapidOCR
        engine = RapidOCR()

        def run(path):
            result, _ = engine(path)
            return [(t, float(s)) for _, t, s in (result or [])]
        _OCR = ("rapidocr", run)
        return _OCR
    except Exception:
        pass
    _OCR = ("none", None)
    return _OCR


# ---------- validate ----------

def timestamp(value):
    if not isinstance(value, str):
        return None
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def has_review(out):
    status = out.get("status", {})
    return status.get("visually_reviewed") is not None or status.get("task_qc_pass") is not None


def validate(m):
    errors, warnings = [], []
    if not isinstance(m, dict):
        return ["manifest must be an object"], warnings
    for key in ("schema_version", "mode", "brief", "facts", "shots"):
        if key not in m:
            errors.append(f"missing top-level field '{key}'")
    mode = m.get("mode")
    if not isinstance(mode, str) or mode not in MODES:
        errors.append(f"mode must be one of {sorted(MODES)}, got {mode!r}")
    if type(m.get("schema_version")) is not int or m["schema_version"] != 1:
        errors.append("unsupported schema_version (expected 1)")
    brief, facts, shots = m.get("brief"), m.get("facts"), m.get("shots")
    if not isinstance(brief, dict) or not isinstance(facts, dict) or not isinstance(shots, list):
        return errors + ["brief and facts must be objects and shots must be a list"], warnings
    required = brief.get("required_text", [])
    if not isinstance(required, list) or not all(isinstance(t, str) and t.strip() for t in required):
        return errors + ["brief.required_text must be a list of nonempty strings"], warnings
    if mode == "photography" and required:
        errors.append("photography mode must not list required_text (images carry no text)")
    if mode == "ad_concept" and not required:
        warnings.append("ad_concept has no required_text; the exact name and headline cannot be checked")
    for g in ("visible", "claims", "unknowns"):
        if g not in facts:
            warnings.append(f"facts.{g} missing; keep the three groups apart")

    if not shots:
        errors.append("no shots")
    seen = set()
    for index, s in enumerate(shots):
        if not isinstance(s, dict):
            errors.append(f"shots[{index}] must be an object")
            continue
        sid = s.get("id")
        if not isinstance(sid, str) or not sid.strip():
            errors.append(f"shots[{index}].id must be a nonempty string")
            continue
        if sid in seen:
            errors.append(f"duplicate shot id {sid}")
        seen.add(sid)
        if parse_ratio(s.get("ratio")) is None:
            errors.append(f"{sid}: ratio must look like 3:4, got {s.get('ratio')!r}")
        if type(s.get("has_model")) is not bool:
            errors.append(f"{sid}: has_model must be true or false")
        moment = s.get("moment")
        if s.get("has_model") and not (isinstance(moment, str) and moment.strip()):
            errors.append(f"{sid}: model shot needs a specific moment or action")
        outputs = s.get("outputs", [])
        if not isinstance(outputs, list):
            errors.append(f"{sid}: outputs must be a list")
            continue
        for o in outputs:
            if not isinstance(o, dict):
                errors.append(f"{sid}: each output must be an object")
                continue
            if o.get("file") is not None and not isinstance(o["file"], str):
                errors.append(f"{sid}: file must be a path string or null")
            checks = o.get("auto_checks")
            if checks is not None and not isinstance(checks, dict):
                errors.append(f"{sid}: auto_checks must be an object or null")
            if isinstance(checks, dict):
                flags = checks.get("flags")
                if flags is not None and not (isinstance(flags, list) and all(isinstance(f, str) for f in flags)):
                    errors.append(f"{sid}: auto_checks.flags must be a list of strings or null")
                if any(checks.get(k) is not None and not isinstance(checks[k], str) for k in ("ocr_engine", "ocr")):
                    errors.append(f"{sid}: auto_checks OCR fields must be strings or null")
            st = o.get("status", {})
            if not isinstance(st, dict):
                errors.append(f"{sid}: status must be an object")
                continue
            if has_review(o):
                checked = timestamp(checks.get("checked_at")) if isinstance(checks, dict) else None
                reviewed = timestamp(o.get("reviewed_at"))
                if checked is None or reviewed is None:
                    errors.append(f"{sid}: a recorded visual/QC decision requires auto_checks.checked_at and reviewed_at with time zones")
                elif checked > reviewed:
                    errors.append(f"{sid}: auto_checks.checked_at is later than reviewed_at; inspect the checked image again")
            for k in STATUS_KEYS:
                if st.get(k) is not None and type(st[k]) is not bool:
                    errors.append(f"{sid}: status.{k} must be true, false or null")
            if o.get("grade") is not None and (not isinstance(o["grade"], str) or o["grade"] not in GRADES):
                errors.append(f"{sid}: grade must be one of commercial-grade, close, not usable or null")
            if st.get("task_qc_pass") and o.get("critical_failures"):
                errors.append(f"{sid}: task_qc_pass is true but critical_failures are recorded")
            if st.get("task_qc_pass") is True and (st.get("visually_reviewed") is not True
                    or st.get("generated") is not True or o.get("grade") not in ("commercial-grade", "close")):
                errors.append(f"{sid}: passing QC requires a generated, visually reviewed image with a usable grade")
    if errors:
        return errors, warnings
    if any(s["has_model"] for s in shots) and not (isinstance(m.get("cast"), dict) and m["cast"]):
        errors.append("model shots present but no cast")

    # Series diversity: the failure modes the README documents.
    def key(s):
        return (norm_phrase(s.get("framing")), norm_phrase(s.get("moment")),
                norm_phrase(s.get("product_position")))
    groups = {}
    for s in shots:
        groups.setdefault(key(s), []).append(s.get("id"))
    for k, ids in groups.items():
        if len(ids) > 1 and any(k):
            warnings.append(f"shots {', '.join(ids)} share framing, moment and product position")
    face = [s.get("id") for s in shots if s.get("has_model")
            and FACE_RE.search(str(s.get("product_position") or ""))]
    if len(face) > 1 and len(face) == sum(s["has_model"] for s in shots):
        warnings.append(f"check whether all model shots ({', '.join(face)}) hold the product beside the face")
    still = {}
    for s in shots:
        if not s.get("has_model"):
            still.setdefault(norm_phrase(s.get("product_position")), []).append(s.get("id"))
    for pos, ids in still.items():
        if len(ids) > 1 and pos:
            warnings.append(f"product-only shots {', '.join(ids)} repeat one arrangement: {pos!r}")
    return errors, warnings


# ---------- check ----------

@lru_cache(maxsize=1)
def ocr_environment():
    def version(name):
        try:
            return metadata.version(name)
        except metadata.PackageNotFoundError:
            return None
    return {"rapidocr_package": "rapidocr-onnxruntime", "rapidocr_version": version("rapidocr-onnxruntime"),
            "onnxruntime": version("onnxruntime"), "python": platform.python_version(), "platform": platform.platform()}


def inspect_output(m, shot, out, base):
    path = os.path.join(base, out.get("file") or "")
    ac = {}
    flags = []
    if not out.get("file") or not os.path.isfile(path):
        ac["file_exists"] = False
        flags.append("file missing")
        out.setdefault("status", {})["file_verified"] = False
        return ac, flags
    ac["file_exists"] = True
    decodes, w, h, note = read_image(path)
    ac["decodes"] = decodes
    if note:
        ac["note"] = note
    status = out.setdefault("status", {})
    if decodes is True:
        status["file_verified"] = True
    elif decodes is False:
        status["file_verified"] = False
        flags.append("file does not decode")
        return ac, flags
    else:
        status["file_verified"] = None
    ac["width"], ac["height"] = w, h
    want = parse_ratio(shot.get("ratio"))
    if want and w and h:
        got = w / h
        ac["ratio_expected"] = shot.get("ratio")
        ac["ratio_actual"] = round(got, 4)
        delta = abs(got - want) / want
        ac["ratio_ok"] = delta <= RATIO_TOLERANCE or math.isclose(delta, RATIO_TOLERANCE, abs_tol=1e-12)
        if not ac["ratio_ok"]:
            flags.append(f"ratio {w}x{h} does not match {shot.get('ratio')}")

    name, run = ocr_engine()
    ac["ocr_engine"] = name
    ac["ocr_environment"] = ocr_environment()
    if run is None:
        ac["ocr"] = "not run: no local OCR engine installed"
        return ac, flags
    try:
        items = [(t, s) for t, s in run(path) if t.strip()]
    except Exception as e:
        ac["ocr"] = f"not run: {e.__class__.__name__}"
        return ac, flags
    ac["ocr_text"] = [t for t, _ in items][:20]
    if m.get("mode") == "photography":
        detected, possible = [], []
        for text, confidence in items:
            if len("".join(text.split())) >= 2 and confidence >= PHOTO_MIN_CONFIDENCE:
                detected.append(text)
            else:
                possible.append({"text": text, "confidence": confidence})
        ac["text_detected"] = bool(detected)
        ac["possible_text"] = possible
        ac["min_confidence"] = PHOTO_MIN_CONFIDENCE
        if detected:
            flags.append("OCR candidate for visual review: " + " | ".join(detected[:5]))
    else:
        joined = "".join(t for t, _ in items)
        found = {}
        for req in (m.get("brief") or {}).get("required_text") or []:
            result, score, read = match_required(req, joined)
            found[req] = {"result": result, "similarity": score, "ocr_read": read}
            if result == "approximate":
                flags.append(f"required text only approximately matched, check by eye: "
                             f"{req} (OCR read {read})")
            elif result == "not_found":
                flags.append(f"required text not found by OCR: {req}")
        ac["required_text_found"] = found
    return ac, flags


def check_output(m, shot, out, base):
    auto, flags = inspect_output(m, shot, out, base)
    auto["checked_at"] = datetime.now(timezone.utc).isoformat(timespec="microseconds")
    return auto, flags


def check(m, base, shot_id=None):
    rows = []
    for shot in m.get("shots") or []:
        if shot_id is not None and shot["id"] != shot_id:
            continue
        for out in shot.get("outputs") or []:
            if has_review(out):
                continue
            ac, flags = check_output(m, shot, out, base)
            ac["flags"] = flags
            out["auto_checks"] = ac
            rows.append((shot.get("id"), out.get("file"), flags, ac))
    return rows


# ---------- summary ----------

def plan_table(manifest):
    direction = manifest.get("direction")
    if not (isinstance(direction, dict) and direction.get("source") in ("user_supplied", "user_selected")
            and isinstance(direction.get("title"), str) and direction["title"].strip()):
        raise ValueError("plan requires a named direction supplied or selected by the user")
    fields = ("id", "placement", "ratio", "role", "framing", "moment", "product_position")
    size = manifest["brief"].get("product_size")
    if size is not None and not isinstance(size, str):
        raise ValueError("brief.product_size must be text or null")
    size = (size or "").strip() or "未提供"
    rows = ["| 镜头 | 版位 | 比例 | 作用 | 景别 | 时刻 | 产品位置 | 产品尺寸 |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for shot in manifest["shots"]:
        values = []
        for key in fields:
            value = shot.get(key)
            if key == "moment" and not shot["has_model"] and not value:
                value = "—"
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{shot['id']}: missing or invalid plan field {key}")
            values.append(value)
        cells = [html.escape(" ".join(v.split()), quote=False).replace("\\", "\\\\").replace("|", "\\|")
                 for v in (*values, size)]
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows)


def mark(v):
    return {True: "yes", False: "NO", None: "-"}.get(v, str(v))


def summary(m):
    lines = ["shot | file | ratio | " + " | ".join(STATUS_KEYS) + " | grade | decode | OCR | auto flags"]
    for shot in m.get("shots") or []:
        outs = shot.get("outputs") or []
        if not outs:
            lines.append(f"{shot.get('id')} | (not generated) | {shot.get('ratio')} |"
                         + " - |" * len(STATUS_KEYS) + " - | - | not run | -")
        for o in outs:
            st = o.get("status") or {}
            ac = o.get("auto_checks") or {}
            flags = ac.get("flags")
            flag_text = "not checked" if flags is None else (", ".join(flags) or "none")
            lines.append(" | ".join([str(shot.get("id")), str(o.get("file")), str(shot.get("ratio"))]
                                    + [mark(st.get(k)) for k in STATUS_KEYS]
                                    + [str(o.get("grade") or "-"), str(ac.get("decodes", "-")),
                                       ac.get("ocr") or ac.get("ocr_engine") or "not run", flag_text]))
    return "\n".join(lines)


# ---------- fictional ad with a product name and headline as its only copy ----------

def ad_fields(value, path=""):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from ad_fields(child, f"{path}.{key}" if path else key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from ad_fields(child, f"{path}[{index}]")
    else:
        yield path, value


def exact_text_ad(brief):
    inputs = ("subject", "pose", "product_name", "header")
    if not isinstance(brief, dict) or any(not isinstance(brief.get(k), str) or not brief[k].strip() for k in inputs):
        raise ValueError("provide subject, pose, product_name and header as nonempty strings")
    extra = brief.keys() - set(inputs) - {"has_reference", "aspect_ratio"}
    if extra:
        raise ValueError(f"additional constraints need the full adapter: {', '.join(sorted(extra))}")
    if type(brief.get("has_reference", False)) is not bool:
        raise ValueError("has_reference must be true or false")
    if "aspect_ratio" in brief and (not isinstance(brief["aspect_ratio"], str) or not parse_ratio(brief["aspect_ratio"])):
        raise ValueError("aspect_ratio must be a positive W:H ratio")

    template = Path(__file__).resolve().parents[1] / "references/ad-original.json"
    original = json.loads(template.read_text(encoding="utf-8"))
    final = copy.deepcopy(original)
    final["user_inputs"].update({k: brief[k] for k in inputs})
    final["product_design"]["name"] = brief["product_name"]
    final["typography"]["main_header"] = brief["header"]
    if not brief.get("has_reference"):
        final["task"] = final["task"].replace(" using the uploaded reference image as visual inspiration", "", 1)
    if "aspect_ratio" in brief:
        final["output"]["aspect_ratio"] = brief["aspect_ratio"]
    product = final["product_design"]
    product["branding"] += " Graphic marks may contain only the permitted readable text."
    product["text_accuracy"] = "Preserve the supplied product name exactly. Use only the permitted text on packaging."
    final["typography"]["supporting_copy"] = "Do not add supporting copy or other readable text."
    final["strict_rules"].append("The only readable text permitted anywhere in the image is the supplied product name "
                                 "and headline. Render both verbatim, preserving their spelling and punctuation.")

    # Compare the two finished objects so the delivery notes describe what actually changed.
    before, after = dict(ad_fields(original)), dict(ad_fields(final))
    changes = []
    for key, value in after.items():
        if key in before and value == before[key]:
            continue
        change = {"field": key}
        if key in before:
            change["before"] = before[key]
        change["after"] = value
        changes.append(change)
    return json.dumps({"field_changes": changes, "image_prompt": final}, ensure_ascii=False, indent=2)


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("validate", "plan", "check", "summary", "ad-exact-text"))
    parser.add_argument("manifest", metavar="FILE", help="campaign manifest or ad-exact-text input brief")
    parser.add_argument("--shot", metavar="ID", help="check pending outputs of this shot only")
    try:
        args = parser.parse_args(argv[1:])
    except SystemExit as exc:
        return exc.code
    cmd, path = args.command, args.manifest
    if args.shot is not None and cmd != "check":
        print("ERROR: --shot is only available for check", file=sys.stderr)
        return 2
    try:
        with open(path, "rb") as f:
            original = f.read()
        m = json.loads(original)
    except (OSError, ValueError) as e:
        print(f"ERROR: cannot read {path}: {e}")
        return 2
    if cmd == "ad-exact-text":
        try:
            print(exact_text_ad(m))
        except (OSError, ValueError, KeyError) as e:
            print(f"ERROR: cannot prepare exact-text ad: {e}", file=sys.stderr)
            return 2
        return 0
    errors, warnings = validate(m)
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    if cmd == "validate":
        if not errors and not warnings:
            print("OK: plan passes validation")
        return 2 if errors else (1 if warnings else 0)
    if errors:
        return 2
    if cmd == "plan":
        try:
            print(plan_table(m))
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
        return 1 if warnings else 0
    if cmd == "summary":
        print(summary(m))
        return 1 if warnings else 0
    targets = [shot for shot in m["shots"] if args.shot is None or shot["id"] == args.shot]
    if not targets:
        print(f"ERROR: unknown shot {args.shot}", file=sys.stderr)
        return 2
    outputs = [out for shot in targets for out in shot.get("outputs", [])]
    if args.shot is not None and not outputs:
        print(f"ERROR: {args.shot} has no recorded output", file=sys.stderr)
        return 2
    retained = sum(has_review(out) for out in outputs)
    if retained:
        print(f"Retained {retained} previously reviewed output(s); no new check for these records.")
        if retained == len(outputs):
            return 1 if warnings else 0
    rows = check(m, os.path.dirname(os.path.abspath(path)), args.shot)
    try:
        save(path, m, original)
    except (OSError, ValueError) as exc:
        print(f"ERROR: could not save check results: {exc}")
        return 2
    if not rows:
        print("No outputs recorded yet.")
    for sid, f, flags, ac in rows:
        ocr = ac.get("ocr", f"OCR: {ac.get('ocr_engine', '-')}")
        print(f"{sid} {f}: {'; '.join(flags) if flags else 'no automatic flags'} ({ocr})")
    print("Automatic checks feed the visual review; they do not replace it.")
    return 1 if warnings or any(r[2] for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
