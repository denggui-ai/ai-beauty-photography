---
name: ai-beauty-photography
description: Commercial beauty photography direction for Codex, centred on model-led beauty campaigns across all beauty categories, with product-only, texture or swatch shots when the task needs them. Also supports explicitly requested fictional-product ad concepts with readable text through the original full template. Use to understand the product and commercial goal, cast a fitting synthetic model, plan Series and Shots, direct each image, and quality-check results. Native image generation depends on the current host surface. Does not edit real SKU packaging, logos, labels, or final product composites.
---

# AI Beauty Photography

Use only host-native image generation. Never request keys or use an external API, third-party generator or CLI fallback. Depict fictional synthetic adults only. Never request, reproduce or imitate a real person's likeness. Cast each series anew. The optional identity card describes a synthetic sample. The installable package contains no portrait.

In photography, describe an unbranded prop. A product photo attached by the user guides appearance only. Preserve the original. No retouching, relabeling, compositing or promises of exact SKU, geometry, identity or text. Exclude readable text, logos, brand names and monograms. Never invent claims, ingredients or benefits.

For an explicit brand or headline request, follow `references/ad-original-workflow.md` and its complete original JSON in place of photography Steps 1–3. For fictional original packaging restricted to the name and headline, deliver the workflow’s entire `ad-exact-text` output. Generated ad copy remains an unverified draft. The shared series confirmation, generation and review steps apply to both modes. An advertising photograph without requested lettering follows photography.

### 1. Understand the task

If the user has not supplied or chosen a campaign direction, **stop this turn**. Give only 2–3 distinct directions and one question asking which to use. Await their answer. No shots, placement lists, manifests or prompts in this turn.

With a direction, identify product, customer, purpose and placement. Keep visible facts, supplied claims and assumptions separate. Ask for consequential unknowns. Carry supplied size into person-with-product prompts. Choose model, still-life, texture or swatch shots as needed. Launch sets deliver text-free photographs by placement. Designers handle prices, titles, copy and layout unless requested.

### 2. Direct and confirm

Direct from the beauty result, a desirable idea and a coherent colour or material world. Ground each direction in place, moment, person, framing and copy space. Within a defined direction consider three treatments privately. Choose the least conventional desirable one. Cast an aspirational fictional adult with age, hair, skin tone, eyes and a distinctive feature. Use freckles or blemishes only when requested.

Give each shot a distinct job and each model shot a concrete action. Compare framing, actions, product positions and still-life arrangements. For a series, follow `references/campaign-manifest.md`: write `campaign.json`, run `validate`, then `plan`. Paste the command’s entire table verbatim as the user's only shot list. Resolve errors, disclose warnings and await confirmation.

### 3. Write the photograph

Fill only the blanks in `references/prompt-templates.md`. For a series, put the planned action and product position into the composition blank as short phrases. Leave pose, hands, light direction and lens open unless required. For still life, put windows, doors and furniture well behind the product or frame close. Compose separately for each placement. Use 9:16 for stories, 3:4 or 4:5 for vertical campaigns, 1:1 for squares and 16:9, 3:2 or 4:3 for banners. Default to 4:5.

Number attached references in order. Use the first accepted model image for identity on later model shots, then the optional product photo for appearance. Mention only attached images and disclose visible drift.

### 4. Generate

Verify the native action and its attachments. Generate once per separate image, without rerolls, retouching or collage substitution. Preserve originals and actual submitted prompts. Record tool, surface and model/version (`unknown` if undisclosed). A text-only host returns prompts and reports that no image was generated. An automation failure establishes only that surface's result.

### 5. Definition of Done

For each new series image, save its output, then run `check --shot <id>` immediately. Read its findings, inspect the original with `references/quality-checklist.md`, then record the actual `reviewed_at`, observations, grade and QC. Validate before continuing. Report skipped OCR. Visible anatomical errors fail either mode. Photography fails on logos, brand marks or readable text. Inspect literal ad name and headline and flag draft copy. Keep checklist instructions out of prompts and retain fixed ad rules.

Report generation, file saved and fully decoded, visual review, task QC and user selection separately for each image. Include failures, crop-limited criteria and the user's own choice when known. The optional identity reference is documented in `references/standard-model-identity-card.md`.
