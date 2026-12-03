# Changelog

## v0.4.2

- Series planning and per-shot checks use a local helper. The full response for a fictional ad restricted to the product name and headline contains `field_changes` and `image_prompt`. The workflow now names `image_prompt` as the only value to submit and save as the generation prompt. Other constraints use the existing manual adaptation of the original template.
- **Evidence for this version.** Six independent text-only first turns used the same package and the original four assertions per case. Case 25 scored 4/4, 4/4 and 3/4. All three preserved the supplied packaging, name and headline. The third reply removed the original skin imperfections and prohibited freckles and blemishes. Case 26 scored 4/4, 3/4 and 4/4. Every prompt preserved the two literal strings. In runs one and three the user received the complete prompt and all eleven actual changes. In run two the helper produced both fields, but the final reply included only the prompt. The batch passed 22 of 24 assertions, with four of six replies passing all four. Image submission, rendered text and layout were untested in this batch.

- **Saved prompt observation.** In the first case-26 text session, the file named `final-prompt.json` contained the entire response object, including the change list. The four original assertions grade the visible reply. No generation call established which payload would actually be submitted.

### Evidence from the preceding local revisions

- Fictional ads allowing original packaging and exactly two readable strings use `ad-exact-text`. It fills the installed original template, restricts readable copy to the supplied name and headline, and retains the template’s layout and typography decisions. It compares the resulting values with the original and returns one JSON object containing `field_changes` and the complete `image_prompt`. The latter is the image-generation input.
- **Evidence, first candidate.** Case 25 scored 3/4, 3/4 and 3/4. The first reply imposed morning light and warm neutrals, the second fixed the window setting, directional light and palette, and the third replaced the skin-realism rule. Each missed assertion 3. Case 26 also scored 3/4, 3/4 and 3/4. All three delivered the complete prompt and left repetition, wrapping and placement open. Each missed assertion 1 because the field changes appeared only in the tool output. This batch passed 18 of 24 assertions across six independent first turns.
- **Evidence, final package.** Case 26 scored 4/4, 4/4 and 4/4 on the original prompt and assertions in three new independent first turns. Each user-visible final message was a single JSON object with accurate `field_changes` and a complete `image_prompt`. Each change list matched all ten replacements and one addition when compared with the installed original. Each prompt retained all 12 top-level and 50 original leaf fields. All three preserved the literal name and headline and left repetition, wrapping and placement open. The final batch passed 12 of 12 assertions. Case 25 retains its first-batch results. The three runtime files it read are byte-identical across the two packages.
- **Structural checks.** The revised single-object format was replayed locally with all three actual case-26 inputs. In each replay all eleven changed fields matched an independent comparison and the complete prompt was identical to the first candidate’s delivered prompt. The original ad template and both evaluation cases remain byte-identical to v0.4.1. All 33 unit tests passed with the optional OCR dependencies present. The standard interpreter passed 31 with two optional skips. A read-only DeepSeek review of the adapter and its tests reported no blocking finding for the current inputs. Image generation was outside the scope of these checks.

### v0.4.1 local validation

- Photography requests without a campaign direction stop at two or three choices and one question. After the user supplies or selects a direction, `plan` renders the shot table directly from the manifest and repeats the brief's product size in every row.
- `check --shot ID` checks the new outputs of one shot. It timestamps completion and preserves reviewed attempts. Recording a visual or task-QC decision requires a time-zoned review timestamp at or after that output's check.
- Photography flags OCR lines with at least two nonspace characters at confidence 0.70 or above. Other nonempty readings appear under `possible_text`. Ad matching retains single characters. OCR checks record the engine, runtime, Python and platform versions.
- **Evidence.** Three independent first turns per case and version, four assertions each. For v0.2.0 and v0.4.1 respectively, case 25 scored 4/4/4 and 4/4/4, case 26 scored 3/4/4 and 2/2/2, and cases 30 and 32 each scored 0/0/0 and 4/4/4. In all three candidate case-26 replies the JSON parsed and retained the two strings, but the reply omitted the field-change list and imposed copy repetition or placement limits. The case-30 follow-up displayed the exact 20-row table with the supplied bottle height in every row, including all four model shots.
- **Image and OCR evidence.** Case 32 generated four native originals once each. All four decoded at 1086 × 1448. Host tool events put each targeted check before opening the saved image and recording its verdict. All four passed the visual task review, two graded `close`, and all four user selections were pending. On 30 text-free sample photos, the previous rule flagged 13. The new rule flagged three at 0.60 and zero at 0.70. At 0.70, 13 photos retained possible readings and all six positive-control ads were detected. Ad mode found text in all six, with eight exact and four approximate required strings out of twelve. Calibration, the install-package repeat and the four new photos used rapidocr-onnxruntime 1.4.4, onnxruntime 1.32.0, CPython 3.12.13 and macOS 26.6.2 arm64. No held-out OCR set was tested.
- **Unit and package evidence.** All 30 tests passed in the OCR environment above. On CPython 3.14.6, macOS 26.6.2 arm64, without rapidocr-onnxruntime or onnxruntime, 28 passed and two OCR cases skipped. The ten-file review archive reproduced byte for byte. A manifest containing an untimed historical verdict requires migration before further checks. Preserve the original and clear the old review decisions in a working copy before a fresh check and inspection.

### v0.4.0 local validation

- Multi-image plans and per-output statuses live in a local campaign manifest. Confirm the validated plan, preserve the submitted prompts and native originals, and report automated checks separately from the visual verdict and user selection.
- The local checker validates supported manifests, verifies decoded files and the requested ratio, and reports optional OCR. Header-only checks and skipped OCR remain explicit. A literal ad-text match preserves punctuation and case. Every nonblank OCR result in photography warrants inspection.
- Added source case 32 and regressions for invalid plans, status contradictions, damaged files without Pillow, OCR semantics and the inclusive ratio boundary.
- **Unit and package evidence.** The proposed checker passed 16 cases with two optional OCR skips, and all 18 with RapidOCR. The revised checker passed 23 with two skips, and all 25 with RapidOCR, including malformed saved checks. The revised install archive had ten files, reproduced byte for byte and validated a plan after extraction.
- **OCR evidence.** On the same six ads and thirty text-free photographs, both checkers detected text in all six ads. The proposed checker flagged three photographs. The revised checker includes single-character readings and flagged thirteen. Of twelve required ad strings, the revised checker reported eight exact and four approximate matches.
- **Workflow evidence.** Case 32 wrote and validated the plan before confirmation, generated four originals once each, and reported five separate statuses. All four passed visual task QC. The last three visual verdicts preceded their automatic checks, so the proposed workflow passed five of six assertions. OCR was recorded as unrun in that session. The final wording was tested through plan confirmation only.

### v0.3.0 local validation

- Added concrete moments for series, a pre-confirmation diversity check, still-life scale cues and a text-free launch plan organized by placement. Added cases 29–31.
- Clarified the two headline destinations, the original template’s fixed rules and the availability of the synthetic sample. The accepted original ad template and actual historical example prompts are preserved.
- **Text evidence.** Across twelve photography and six advertising cases, the v0.2.0 baseline passed 95/96 assertions and the combined proposal passed 91/96. An initial revision passed 95/96. The final install archive passed 94/96, with 72/72 photography assertions and complete-object matches for ads 23 and 28. Ad 25 changed unrelated composition fields and ad 26 added copy-placement and repetition limits. Two final photography sessions confirmed the first direction after the tester missed a different recommendation. Their prompts followed the direction actually confirmed.
- **Series evidence.** Case 29 generated five originals once each. Four action types were clearly visible and four images passed task QC. For the final wording, the text replies for cases 29 and 31 passed all ten assertions. Case 30 passed three of five. It chose the vanity direction without waiting and omitted the supplied bottle height from the individual rows shown to the user, although the saved plan included it in all ten relevant shots.

## v0.2.0

- More examples (2026-12-02): added one original-template ad each for fictional fragrance, blush and eyeshadow, with complete prompt downloads and author visual-check notes. Each was generated once; no retouching. Updated both README galleries. Extra brands, copy and registration symbols are unverified generated drafts. Runtime and release assets remain unchanged.
- Gallery update (2026-12-02): published the three accepted ad-concept images with their inputs and complete submitted JSON; refreshed the README hero and Chinese/English example links. This documentation update leaves the runtime and release archive unchanged.
- Added an optional beauty ad-concept route for explicitly requested readable brand/headline text. The full original JSON is preserved; the four inputs are filled mechanically. Ordinary photography remains text-free.
- Existing packaging and exact-text restrictions receive a field-change summary and a complete adapted JSON in the same reply. Supporting copy is an unverified draft, and real SKU or print-ready text fidelity is not guaranteed.
- Added the two runtime dependencies to the release allowlist and a packaging regression that fails when they are missing. Updated usage notes, both READMEs and six source evaluation cases.
- Evidence: six explicit-loading text cases, focused adapter retests, three accepted ad images; 12 photography cases on both versions passed 72/72 text assertions each. All 12 candidate photos were saved, including one unchanged-prompt continuation after an output moderation block. Codex found no clear overall regression against historical images. Implicit triggering and fresh-host installation are unverified.
- Release attachments include the runtime zip, its SHA-256 sidecar and a self-contained Chinese USER-GUIDE.html. The guide is outside the runtime payload. The initial release included no new example images; subsequent gallery entries above record the published examples. Private test artifacts remain excluded.

## v0.1.9

- No change to the Skill itself.
- README: a first screen with a 3×2 grid of six published example images (no new images), and a three-step start: install from the Release zip, one request that shows directions without generating, then one image.
- New English README (`README.en.md`), translated from the Chinese README, plus a note on getting replies in English; the two link to each other.
- Release assets: `ai-beauty-photography-v0.1.9.zip` (the Skill folder with the MIT licence) and its `.sha256`.
- New issue template for first-use feedback (Chinese and English).

## v0.1.8

- Skill: when a person or hand will appear with the product and its size is unknown, the Skill now asks for the real size and the template carries a likely size (one text-only A/B run: the new version asked for the bottle height, the old one did not; estimating an unknown size is untested) (`SKILL.md` step 1; `references/prompt-templates.md` product blank). Total length unchanged (1691 words).
- README: new section on planning a full product-launch set (main images, detail page, banners, in-app ads, Xiaohongshu and Douyin covers, splash): give a campaign direction first, tell the Skill the product size when a model appears, and two known limits (still lifes next to windows or doorways may still be drawn too large; still-life compositions in one set tend to look alike). Evidence added to the evidence section.
- Examples: the seaside fragrance case now links to the "Light collection" case built from its third direction.
- evals: case 22 (model holding a serum, size not given).

## v0.1.7

- No change to the Skill itself.
- README: new section on using the Skill for ecommerce detail pages — what it delivers (a planned set of photos, about 8, at most 12) and what it does not (selling-point text, ingredient or claim graphics, spec tables, page layout, white-background hero shots); what must be checked against the real product (swatch and on-face colour, label and exact size, real effects such as emulsifying); aspect-ratio advice and the ratios tested. Evidence: one text-only detail-page plan each for a lipstick and a cleansing oil (no text in images, no invented claims), and the cleansing oil's three usage-step shots made once each, all three judged usable.

## v0.1.6

- No change to the Skill itself.
- `examples/fragrance-light-full-set.md`: the same fragrance request and product photo as the seaside case, taking the Skill's third direction instead → the Skill's 7-shot plan (5 with the model, 2 product-only still lifes) → the first model was judged plain by the user, so the Skill was asked to rewrite only the casting and the first image was made again → 7 images, each with its final prompt. One image per shot (the first shot twice, the rejected one not published), unselected and unretouched; the project owner judged this set only fair, a step below the seaside set.
- README: the new case.

## v0.1.5

- No change to the Skill itself.
- `examples/fragrance-seaside-full-set.md`: one request with the user's product photo asking for a full set with the image count left to the Skill → 3 directions and a 7-image plan (5 with the model, 2 product-only still lifes) → the user picks a direction and asks that the model shots not all hold the bottle by the face → the Skill's shot-by-shot plan → 7 images, each with its final prompt. The first image is the identity reference for the other model shots; the still lifes attach only the product photo. One image per shot, unselected and unretouched; all 7 judged usable by the project owner.
- README: the new case; evidence for shots without a model (product still lifes usable; one texture close-up only fair, the liquid read as water or gel).

## v0.1.4

- Skill: when casting the model, the one distinctive feature is no longer freckles or blemishes unless the brief asks for them (`SKILL.md` casting line and the model blank in `references/prompt-templates.md`). On the same 12 test requests, directions mentioning freckles went from 8/12 to 0/12, with casting still specific and varied; in a 4-image serum set made with this version, no final prompt mentioned freckles and the faces were judged to show natural skin texture only.
- `evals/evals.json`: casting expectation updated to match.
- README: notes that shots within a set can end up in near-identical poses when the direction describes several of them only as "face plus product"; ask the Skill to rewrite such shots when picking a direction. The cleansing-oil case now states that same-person within each direction is the author's judgement.

## v0.1.3

- No change to the Skill itself.
- `examples/cleansing-oil-three-directions.md`: one request with the user's product photo → the Skill's 3 directions (each already planned as a 4-image set: elevator poster 3:4, ecommerce hero 1:1, two feed images 4:5) → all 3 directions generated, 12 images, each with its final prompt. Within a direction the first image is the identity reference for the other three. One image per shot, unselected and unretouched; one first-shot run was rerun after a network failure produced no image.

## v0.1.2

- No change to the Skill itself.
- `examples/six-categories.md`: the 12 test requests behind the README evidence (lip, eye, base, skin, fragrance, tools; two each), one image per request, unselected and unretouched, shown as one contact sheet with each original request and the direction taken.

## v0.1.1

- No change to the Skill itself.
- `examples/`: a third end-to-end case, a matte red lipstick with the user's own product photo attached and a two-image series that reuses the first image as the model's identity reference (one planned lip close-up was blocked by the image platform's output moderation and is reported, not rerun).
- README evidence: with an attached product photo, product appearance matched the photo in 3/3 test images (2/3 judged usable; one awkward grip); one later shot in a series was judged the same person as the first. Small samples; see README.

## v0.1

- First public version of the `ai-beauty-photography` Codex Skill: product and task understanding, 2–3 distinct directions for the user to pick (each one image with a real place, moment, person and framing with room for logo and headline), specific per-product casting of a fictional adult synthetic model, campaign planning, a fill-in prompt template whose copy space comes from the scene itself (sky, wall, shadow, soft background) at the side, top or bottom per ratio, host-native image generation and result checks.
- The Skill itself is text-only: no sample images, no pose library or pose reference images.
- `examples/`: two end-to-end cases (request, directions, chosen direction, final prompt, the single generated image), each one image, unselected and unretouched.
- Known limits: one image per request in a 12-request test across six categories (lip, eye, base, skin, fragrance, tools): 10/12 judged usable by the project owner, every category with at least one; in a same-brief comparison without the Skill, image quality was close once rendered text is ignored, but 11/12 no-Skill images painted ad copy into the picture and nearly all reused one face — the Skill's proven value is the delivery spec (no text, a different model per image, a real place, copy space per ratio, product always in frame), not prettier pictures; model faces still repeat and poses mostly hold the product near the face. Check hands, product structure, brand-like marks and inset/collage elements on every image. See README.
