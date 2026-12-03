[简体中文](README.md) · English

# AI Beauty Photography · A Commercial Beauty Photography Director Skill (Codex)

**Give it a beauty product and a business goal. It picks a creative direction, casts a fictional model, plans the whole set of shots, then makes the images with Codex's built-in image generation.**

![Top row: new fragrance, blush and eyeshadow ad concepts. Bottom row: text-free blush, cleansing oil and fragrance photography](examples/images/hero.jpg)

The top row shows new fragrance, blush and eyeshadow ad examples made with v0.2.0; the bottom row shows default text-free photography. None of these six images was retouched; each case page explains how it was generated. [New ad examples](examples/ad-three-categories.md) · [All examples](#examples) · [Download the latest release](../../releases/latest) · [First-use feedback](../../issues/new?template=first_use.md)

## Get started in three steps

You need Codex. The package contains photography instructions and an optional local Python script. Image generation uses your host account and credits. **The first request gives you a choice of directions.**

**1. Install**

Download `ai-beauty-photography-<version>.zip` and the matching `.sha256` from the [latest release](../../releases/latest), put them in one folder, then verify and extract:

```sh
shasum -a 256 -c ai-beauty-photography-<version>.zip.sha256
unzip ai-beauty-photography-<version>.zip
```

Put the whole extracted `ai-beauty-photography/` folder (with `SKILL.md` inside) where Codex reads Skills, for example `.agents/skills/ai-beauty-photography/` in your project; follow the current Codex documentation for the exact location. If an older copy exists, back it up before replacing it. In a new session, check that the Skill was actually loaded.

**2. Copy one request, no image yet**

> Use $ai-beauty-photography to plan a Xiaohongshu (RED) cover image for a peach cream blush, for women aged 25–35, with a soft, grown-up, natural brand position. Show 2–3 directions first. Do not generate images. Please respond in English.

You should see 2–3 clearly different directions, each naming a real place and time of day, the person and the composition, with no image yet. If it generated an image straight away, or the Skill does not seem to be loaded, go back to step 1.

**3. Pick a direction, make one image**

Reply "Make one image from direction 1." If your host has no built-in image generation, ask "Give me the full prompt for direction 1, without generating" and use it in an image tool you already have. Next time you can attach your own product photo and say what must not change. Afterwards, please fill in the [first-use feedback](../../issues/new?template=first_use.md), including installation problems or a missing image tool.

## v0.2.0: choose text-free photography or an ad with text

Text-free photography remains the default. Asking for an "advertising photograph" alone does not add copy to the image. Explicitly requesting a brand name or headline in the image selects the new ad-concept route.

| Route | Your inputs | What the Skill does |
|---|---|---|
| Text-free photography | Product, audience, placement; size when shown with a person | Offers directions, then writes a photography prompt with room for later design |
| Fictional-product ad with text | Subject, pose, product name, headline; permission for original packaging and draft copy | Fills the complete original JSON, asks only for missing inputs; defaults to 3:4 |
| Existing packaging or exact-text constraints | The four inputs and explicit restrictions | Lists necessary field changes and gives the complete adapted JSON in the same reply, without reconfirming stated requirements |

Try this without generating an image:

> Use $ai-beauty-photography for a 3:4 fictional lipstick ad with readable text. Original packaging and supporting draft copy are allowed. Subject: an original fictional adult East Asian woman, 28, with long black hair. Pose: seated, torso slightly turned, looking at the camera, right hand holding an open lipstick upright by the collarbone. Product name: VELUNE LIP COLOR. Headline: Hold their gaze. Give the full prompt only; do not generate an image. Respond in English.

Expect a complete JSON prompt. Add "Only the product name and headline may appear; no other text" or describe existing packaging when needed. Supporting copy is an unverified draft. Check real-product packaging, text, claims and dimensions before use. This route does not guarantee print-ready lettering or provide copy compliance and final typesetting.

The [offline user guide](../../releases/latest/download/USER-GUIDE.html), a separate Release attachment, covers compatibility, privacy, upgrades and rollback. It does not need to be installed in the Skill folder. The current offline guide is in Chinese; this README covers English usage.

Multi-image shoots save a local `campaign.json`. After you choose a direction, the Skill uses Python 3 to validate the plan and display the shot list. Each generated image goes through the local check before visual review. Pillow enables full decoding and RapidOCR enables offline text checks. The report identifies skipped checks. For a fictional ad restricted to the product name and headline, you receive both `field_changes` and `image_prompt`. Only `image_prompt` is submitted and saved as the generation prompt.

## What it does

You give a beauty product and a business goal (audience, brand position, channel). In its default text-free route, the Skill works like a commercial photography director:

1. **Understands the product and the task**: separates what is visible in the product image, what the brand claims and what is unknown; it does not invent benefits, ingredients or shade performance.
2. **Gives directions first, then casts for the product**: for an open request it first offers 2–3 very different directions, each one a single image with a real place and time of day, the person and the composition, for you to choose; for the chosen direction it casts one specific fictional adult synthetic model (age, hair, skin tone, eyes, one distinctive feature; unless the brief asks for them, the distinctive feature is not freckles or blemishes). The bar is someone the target customer finds very beautiful and wants to be; each series gets a new person. Within one series, the first approved image of the person is the identity reference for later shots.
3. **Plans the campaign**: the business task decides how many images are needed and what each one does, with no fixed template; product still lifes, texture or swatch shots are added when needed.
4. **Writes short prompts**: fills the blanks of one template only: a real place and time with its natural light, the model, the composition (copy space taken from the scene itself — sky, wall, shadow or soft background — placed at the side, top or bottom to suit the frame, for the logo and headline, without shrinking the makeup effect), the key makeup effect, and the product in unbranded packaging; pose, hands, light direction and lens are left to the image model unless the brief asks for them.
5. **Generates and checks**: first confirms that the current Codex host offers built-in image generation, then calls it (without it, it outputs only the shoot brief and prompts), checks every image and reports honestly; no rerolls and no local patching.

It covers all beauty categories (lips, eyes, base, skincare, beauty tools, fragrance and body care), choosing shots and actions by category and product.

## What it does not do

- No real models, no real-person identity transfer, no imitation of real people or celebrities; it only creates fictional adult synthetic people.
- It does not change the packaging, logo or label of a real product, and does not composite final product images; SKU text and labels are not guaranteed to match.
- Faces are not guaranteed to match exactly across shots: a series uses the first approved image of the person as the identity reference, and every image is checked for drift.
- No external API calls and no API key; it only uses the image capability built into the current Codex host.

## Contents

| Path | Contents |
|---|---|
| `ai-beauty-photography/SKILL.md` | Main workflow and boundaries of the Skill |
| `ai-beauty-photography/USAGE.md` | Short usage notes |
| `ai-beauty-photography/references/` | Photography template, complete ad JSON and adapter workflow, quality checklist, synthetic model notes |
| `evals/evals.json` | Evaluation cases (including negative cases that should not trigger) |
| `examples/` | Six ad-concept images, a 12-image photography overview across six categories and six complete photography cases, with inputs, final prompts and images |

The Skill describes fictional models and actions in words. The package includes a written sample identity card. Model photographs, a pose catalogue and pose reference images are outside the package.

The Skill is written in English; the example pages are in Chinese. To get replies in English, say so in your request, as in step 2.

## Examples

**New: [Three ad concepts — fragrance, blush and eyeshadow](examples/ad-three-categories.md).** One image per fictional product, using only subject, pose, product name and headline as inputs; the full template chooses the scene and layout. The page includes each image, its four inputs and the complete submitted JSON as a download. Extra branding and copy remain unverified drafts.

[Ad concepts — original template, existing packaging and exact text](examples/ad-concepts.md). Three 3:4 images: lipstick, serum and lipstick. The page includes the four inputs or original request, the complete submitted JSON and each image. No reference images, retries or retouching were used in these three runs. The serum packaging came only from a written description; real-product fidelity was not tested.

Photography overview: [six categories × 12 requests](examples/six-categories.md), one image per request, unselected, combined into one picture.

`examples/` also holds six complete runs from one request to finished images. Directions, prompts and images are shown exactly as produced, each image made once and unselected (in the "Light collection" case the first shot was made again once after changing the model; the image with the earlier model is not included):

- [Peach cream blush · City afternoon](examples/blush-cafe.md) (Xiaohongshu cover, 3:4)
- [Body oil · Terracotta summer](examples/body-oil-terracotta.md) (website banner, 16:9)
- [Matte true-red lipstick · Afternoon gallery](examples/lipstick-gallery-series.md) (Xiaohongshu 3:4, with a product photo, two images in one series)
- [Cleansing oil · one request, three directions, four images each](examples/cleansing-oil-three-directions.md) (with a product photo; elevator poster 3:4 + ecommerce main image 1:1 + two feed ads 4:5; one model per direction)
- [Fragrance · Seaside space · a full set of 7](examples/fragrance-seaside-full-set.md) (with a product photo; the Skill chose the count: 5 with the model + 2 product still lifes, one model)
- [Fragrance · Light collection · a full set of 7](examples/fragrance-light-full-set.md) (the same request, taking direction three; the model was changed once for the first shot; the set was judged fair)

The first two come from one batch of three requests; the third (a sunscreen with a male model) had a bag strap worn in an impossible way, was judged fair and is not included. The lipstick case comes from the product-photo test; the single images for the other two requests in that batch (serum, cleansing oil) are not included, and the hand holding the serum bottle was awkward. The cleansing oil case is a later full set made with the same product photo.

## For ecommerce detail pages

The default photography route covers only the photography part of a detail page. Ask for "a set of image assets for a product detail page"; ideally also state the platform, aspect ratio and confirmed selling points.

- **What it delivers:** a set of photos planned by position on the page: opening mood, usage scene, on-face effect, hand-held scale, product still life and details, texture and a closing image, plus swatches or usage steps by category. About 8 images is recommended, 12 at most; more usually repeats the same content.
- **What it does not deliver:** selling-point text, ingredient or benefit graphics, spec tables, long-page layout, white-background hero shots. There is no text in the images, but space is left for it; use real photos for white-background hero shots.
- **Check against the real product:** swatch and on-face colour (generated colour is not guaranteed to match the product), label and exact size, real effects such as emulsifying. The Skill flags some of these when planning; compare each image with the product before use.
- **Aspect ratios:** a detail page has a fixed width and open height. 3:4 or 4:5 suits people and scenes, 1:1 suits details and still lifes; keeping a set to at most two ratios makes it line up better. Output width: about 1100–1250 px for 3:4, 4:5 and 1:1, about 1000 px for 2:3, about 940 px for 9:16 — enough for a 750/790 px wide detail page, not enough for 2× retina. 3:4, 1:1, 4:5, 2:3, 9:16, 3:2 and 16:9 were all tested and came out at the requested ratio.
- **The plan may leave out a slot:** in testing, the lipstick plan had no separate closing image, and the cleansing oil plan had no hand-held scale image and added two suggested slogans; ask the Skill to add or remove these as needed.

## For a full product-launch set

Main images, detail page, store home and campaign banners, in-app ads, Xiaohongshu and Douyin covers, splash screens: the Skill can plan all of these at once as a set of text-free base images (about 30 in testing, each composed for its slot, all at the right ratio). The first time, it usually writes finished designs with headlines and prices (40-plus in testing); add "Our design team does the headlines, copy, prices and layout; you only do the photography, so list every text-free base image needed for every slot, one by one" and it narrows to a photography list. Before using it, note three things:

- **Give a campaign direction first.** If you only say "plan every ecommerce image we need for the launch", the Skill falls back to the most common "morning vanity" skincare scene, and the set is repetitive and looks like ordinary ecommerce photos. Adding one direction sentence to the same request (the test used "amber holding the light — warm golden daylight in modern limestone architecture") makes the whole set follow it; the project lead judged it to have "some brand feel".
- **When a person appears with the product, tell it the product size.** For example, "30 ml dropper bottle, about 10 cm tall with the bulb". With the size, a bottle held by or placed beside the model comes out close to real size; without it, bottles are often drawn too large (as in every earlier test without a size). Since v0.1.8, when a person appears and you have not given a size, the Skill asks once for the volume or height (seen in one test; the new regression exercised estimates when explicitly permitted by the user; estimated size is not a measured dimension).
- **Two known limits:** when a product-only still life sits at the same depth as a large reference such as a window or doorway, the product may still be drawn 2–5 times too large, even with a size; still lifes within one set tend to share the same composition (several "one bottle on a windowsill"). Check the scale of these images one by one, or use a close-up with the reference further back.

## Current evidence (stated plainly)

These are small samples, not evidence of general reliability or repeatability:

- **Text delivery in v0.4.2.** The three existing-packaging replies preserved the product and packaging. One added an unrequested ban on freckles and blemishes. All three exact-text ads returned the complete prompt. Two also showed every field change and one omitted the change list. These runs generated no images.
- **New route in v0.2.0:** six explicitly loaded text cases cover original-template filling, ordinary-photography routing, existing packaging, exact text, missing inputs and a different product/ratio. The adapter cases passed retesting after unnecessary reconfirmation was fixed. One original-template image and one image for each adapter received positive feedback from the project lead. No real product photo was supplied for the packaging case, so it does not establish SKU fidelity.
- **Photography regression:** the old and new versions each ran 12 fresh two-turn text sessions; each passed all 72 predefined assertions. All 12 candidate images were saved and visually reviewed. The lip-gloss output was initially blocked by platform moderation; the unchanged prompt succeeded after the user authorized continuation. Each other case ran once. Against 12 earlier historical images, Codex judged 4 improved, 6 similar and 2 slightly weaker, with no clear overall regression. This was not a blind review or a same-version controlled image experiment. Implicit discovery, installation on a fresh machine and repeatability remain unverified.

The following photography evidence and limitations were recorded on earlier versions:

- **Historical photography baseline:** 6 categories (lips, eyes, base, skincare, fragrance, tools) × 2 requests = 12 requests; directions first, then one image each from the direction the Skill itself recommended. The project lead judged 10/12 usable, with a usable image in every category; the two fair ones had a mascara brush with the wrong structure and a foundation bottle too small in the frame. One image per request. In a control on the same 12 requests without the Skill, image quality was close once text in the images was ignored, but 11 of 12 images had the slogan painted in and the models had nearly the same face. The proven value of the Skill is its delivery standard (no text, a new model per image, real locations, copy space by frame, the product always in the image), not prettier pictures; model faces still repeat, and most poses hold the product up by the face.
- **With your own product photo:** a lipstick, a serum and a cleansing oil, each with one unbranded product photo (stock studio shots, cleaner than casual phone photos), one image each: in all 3 the product's appearance (shape, colour, cap or pump, proportions) matched the photo; the project lead judged 2 usable, and in the third the hand holding the bottle was awkward.
- **Keeping the same model across a series:** with an approved image as the identity reference, one follow-up shot was made and judged by the project lead to be the same person; one series and one follow-up shot only, a very small sample. Another planned lip close-up was blocked by the image platform's output moderation and produced nothing — keep this in mind if you need that kind of shot. The cleansing oil case has three more series of four images each; the same person was judged by the author.
- **Poses within a series can look alike:** in a multi-image set, if the shots in a direction all read "face plus product" and only change framing, the images come out in almost the same pose; series whose direction gives each shot a specific moment or action (pressing the pump, tucking back hair) look clearly different. When picking a direction, read each shot description first and ask the Skill to rewrite similar ones. In the fragrance case the request said "don't have the model holding the bottle by the face in every shot"; the Skill wrote 5 different moments, and the project lead judged all 7 usable; direction three of the same request asked the same, its 5 model shots each had a different moment, and the set was judged fair.
- **No freckles by default (v0.1.4):** models used to be written with freckles (8/12 directions on the same 12 requests mentioned freckles); after v0.1.4 stated that the distinctive feature is not freckles or blemishes unless the brief asks, the same 12 requests gave 0/12, with casting still specific and varied; in a further 4-image serum set, no final prompt mentioned freckles and the project lead judged the faces to show natural skin texture only. The other findings above were measured before this change.
- **Shots without a model:** the 2 product still lifes in the seaside case were judged usable; one more product still life (usable) and one texture close-up (fair: the liquid read as water or gel, and the colour stood out from the set) were tested in the cleansing oil series. Texture has been tested in this one image only; take care if you need it.
- **Ecommerce detail pages:** the Skill planned one detail-page set each for a lipstick and a cleansing oil (text only); neither added text to images or invented benefits, each planned 8 images, and the lipstick plan itself noted that swatches must be checked against the product. The 3 usage-step shots in the cleansing oil plan (applying on the face, emulsifying with water, rinsing) were made once each and the project lead judged all 3 usable. Each category was tested once; the 3 step images do not show the same model.
- **Full launch set:** for one serum and one set of slots, saying only "all ecommerce images" made the Skill first write 43 finished designs; after saying photography only, it narrowed to 31, all in the same vanity scene; after making all of them, the project lead judged them "too repetitive, no international brand feel, ordinary ecommerce photos". Two rounds of rewording the Skill did not change the direction. With one direction sentence added to the request, the plan followed it (again narrowed to 30 base images after the photography-only step); 12 images taken from the list by slot were judged by the project lead to have "some brand feel": 6 usable, 5 fair, 1 not usable (a still life clearly out of scale). Shots with a person and a stated product size were close to real scale; still lifes by a window were still too large. One product, one direction, each image run once.
- **Previous version (trimmed):** 3 images each for a lipstick and an eyeliner, judged by the author a "usable baseline", but studio-like, with several images for the same request looking alike.
- **Early versions (more rules):** in same-condition blind reviews for a blush balm and an eyeliner, the best images came from the group with the Skill; re-judged on "could this be used directly as a commercial ad", none reached commercial grade, and nearly all the unusable ones failed on the hands. These findings do not apply to the current version.
- **Check every image** for the hand, the arm and how they relate to the product, and for any mark on the packaging resembling a real brand, before deciding to use it.

## License

Code and text are under the [MIT License](LICENSE).
