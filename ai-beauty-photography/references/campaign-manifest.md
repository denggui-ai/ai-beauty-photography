# Series manifest

One writer maintains `campaign.json` in the campaign folder. Start it after direction selection, before shot confirmation. Keep facts, claims and unknowns separate.

```json
{
  "schema_version": 1, "campaign_id": "evening-oil", "mode": "photography",
  "brief": {"product": "cleansing oil", "product_size": null, "customer": "adults", "purpose": "launch", "required_text": []},
  "facts": {"visible": [], "claims": [], "unknowns": ["bottle height"]},
  "direction": {"title": "Evening", "source": "user_supplied", "place_moment": "apartment at night"},
  "cast": {"age": 31, "hair": "black bob", "skin_tone": "olive", "eyes": "brown", "distinctive_feature": "arched brows"},
  "identity_reference": null, "product_photo": null,
  "shots": [{"id": "S01", "placement": "cover", "ratio": "3:4", "role": "hero", "has_model": true, "framing": "waist-up", "moment": "taking down her hair", "product_position": "on the shelf", "references": [], "prompt": "", "outputs": []}]
}
```

Use `user_supplied` for a direction in the brief, `user_selected` for a user's choice. Set `brief.product_size` once for every displayed row. Write shot fields in the user's language. Ads use `ad_concept` and required literal strings. Still-life sets use `cast: null`. Record the first accepted identity reference with `shot_id` and `file`.

Set `checker` to the absolute path of `scripts/campaign.py` beside the loaded SKILL.md, `manifest` to the campaign JSON path, and `id` to the current shot ID.

```sh
python3 "$checker" validate "$manifest"
python3 "$checker" plan "$manifest"
python3 "$checker" check "$manifest" --shot "$id"
python3 "$checker" validate "$manifest"
python3 "$checker" summary "$manifest"
```

Present `plan` stdout verbatim. Copy the native original to a manifest-relative path. Append each attempt with file, tool, model, actual prompt, ordered references and `status.generated`. Leave reviews null. Only `check` writes `auto_checks.checked_at`, at completion. After inspection enter output-level `reviewed_at` with timezone, notes, critical failures, grade and status. Repeated checks preserve reviewed attempts. For old untimed reviews preserve the original record before checking and inspecting anew. Never backdate.

Statuses are booleans or null: `generated`, `file_verified`, `visually_reviewed`, `task_qc_pass`, `user_selected`. Only the user selects. Grades: `commercial-grade`, `close`, `not usable` or null. Pillow enables full decode; ratio tolerance is 2%. RapidOCR flags photography lines of ≥2 nonspace characters at ≥0.70 confidence; other candidates appear in `possible_text`. Ads match all OCR lines, including single characters. Inspect exact copy visually. Report skipped checks and keep unverified decisions null. Install dependencies only with permission.
