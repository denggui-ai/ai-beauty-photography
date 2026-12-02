# 案例：带字广告 · 原稿、已有包装与限定文字

这三张展示 v0.2.0 的可选广告概念流程：明确要求把品牌和标题画进图里，才走这条路线。默认摄影仍交付无字底图。

三张均为 3:4，每个任务生成 1 张，未附参考图、未重抽、未修图；均已获项目负责人正向认可。以下保留真实输入和完整生图提示词。只给文字方案的两项需求，在确认后才提交生成。

| 用法 | 产品 | 本次约束 |
|---|---|---|
| 原稿自动设计 | VELUNE LIP COLOR | 四项输入；允许原创包装、视觉设计和辅助文案草稿 |
| 保留已有包装 | 澄序精华液 | 按给定瓶型、颜色和尺寸描述；不增加功效文案 |
| 严格限定文字 | VELUNE LIP COLOR | 只允许产品名和主标题；允许原创包装和无字图形标识 |

## 1. 原稿自动设计 · VELUNE 口红

![原稿自动设计的 VELUNE 口红广告](images/ad-lipstick-original.jpg)

只填写原稿的四项输入，其余创意、环境、配色、光线与排版交给生成模型。主产品名和标题按输入生成；图中「饱满显色 · 丝滑轻盈 · 持久优雅」是自动拟写的未核验草稿，不是已确认的产品事实。

四项输入原文：

```json
{
  "subject": "An original fictional adult East Asian female beauty model, approximately 28 years old, with almond-shaped dark eyes, defined cheekbones, full lips, and long black hair.",
  "pose": "She is seated with her torso turned slightly and her gaze toward the camera. Her right hand holds an uncapped lipstick upright near her collarbone, with the front of the packaging facing the camera. Her left hand rests naturally out of the frame.",
  "product_name": "VELUNE LIP COLOR",
  "header": "把目光，留给你。"
}
```

<details>
<summary>展开实际提交的完整 JSON</summary>

```json
{
  "task": "Create a premium, photorealistic cinematic beauty and product advertisement.",

  "user_inputs": {
    "subject": "An original fictional adult East Asian female beauty model, approximately 28 years old, with almond-shaped dark eyes, defined cheekbones, full lips, and long black hair.",
    "pose": "She is seated with her torso turned slightly and her gaze toward the camera. Her right hand holds an uncapped lipstick upright near her collarbone, with the front of the packaging facing the camera. Her left hand rests naturally out of the frame.",
    "product_name": "VELUNE LIP COLOR",
    "header": "把目光，留给你。"
  },

  "creative_direction": {
    "concept": "Create an original luxury editorial advertising campaign with bold visual storytelling, realistic human details, premium product photography, and sophisticated art direction.",
    "automatic_design": "Automatically generate the ideal advertising concept, environment, color palette, lighting, typography, styling, and supporting visual elements based on the subject and product."
  },

  "subject": {
    "identity": "Generate the subject according to the user's description.",
    "pose": "Follow the user-defined pose accurately.",
    "expression": "Choose a natural, expressive facial expression that complements the campaign.",
    "styling": "Automatically select fashionable clothing, accessories, hairstyle, and makeup appropriate to the product and overall visual concept.",
    "realism": "Natural skin texture, realistic facial anatomy, detailed hair strands, authentic proportions, subtle imperfections, and lifelike expressions."
  },

  "product_design": {
    "name": "VELUNE LIP COLOR",
    "packaging": "Invent premium, realistic packaging appropriate to the product category.",
    "branding": "Create an original brand identity, logo, typography, and packaging layout.",
    "colors": "Automatically select complementary product colors based on the campaign's visual direction.",
    "details": "Include realistic material finishes, reflections, shadows, cap details, labels, and packaging textures.",
    "text_accuracy": "Keep the user-provided product name exactly as written. All additional packaging copy must be relevant, minimal, and legible."
  },

  "composition": {
    "layout": "Create a visually striking commercial advertisement with strong foreground and background separation.",
    "subject_placement": "Position the subject and product naturally according to the user-defined pose.",
    "product_visibility": "Make the product clearly visible and visually prominent without obscuring important subject details.",
    "camera": "Use an appropriate close-up, extreme close-up, medium close-up, or editorial perspective depending on the concept.",
    "depth": "Natural optical depth, realistic perspective, and carefully controlled background separation."
  },

  "environment": {
    "background": "Automatically generate a visually distinctive environment that complements the product and subject.",
    "lighting": "Choose cinematic sunlight, dramatic directional lighting, soft studio illumination, or creative shadows depending on the concept.",
    "atmosphere": "Build an immersive advertising environment with subtle visual storytelling and premium commercial appeal."
  },

  "typography": {
    "main_header": "把目光，留给你。",
    "headline_placement": "Integrate the main header into the composition using bold, sophisticated advertising typography.",
    "supporting_copy": "Automatically generate short, relevant supporting text where appropriate.",
    "design": "Use carefully selected fonts, scale, spacing, contrast, and alignment.",
    "integration": "Typography should feel like an intentional part of the original art direction rather than an overlay."
  },

  "color_grading": {
    "palette": "Automatically develop a cohesive color palette based on the product, subject, and campaign mood.",
    "grading": "Premium commercial color grading with rich tones, realistic highlights, controlled contrast, and natural skin tones."
  },

  "photography": {
    "style": "Ultra-photorealistic luxury beauty and commercial product photography.",
    "lens": "Choose the most suitable 35mm, 50mm, or 85mm photographic perspective.",
    "quality": "High-end advertising campaign, crisp product details, realistic reflections, natural skin texture, subtle film grain, and professional retouching restraint."
  },

  "output": {
    "aspect_ratio": "3:4",
    "resolution": "Ultra-high resolution",
    "quality": "Premium commercial advertising quality",
    "finish": "Visually cohesive, sophisticated, realistic, and publication-ready."
  },

  "strict_rules": [
    "Preserve the exact user-defined subject and pose.",
    "Use the exact user-defined product name.",
    "Use the exact user-defined header.",
    "Automatically generate all remaining creative and design decisions.",
    "Make every campaign visually unique rather than repeating a fixed template.",
    "Ensure product packaging looks physically realistic.",
    "Avoid distorted hands, fingers, facial features, and product geometry.",
    "Avoid generic AI aesthetics, excessive retouching, plastic skin, and artificial textures.",
    "Do not introduce unrelated products or unnecessary promotional text.",
    "Maintain professional advertising composition and visual hierarchy."
  ]
}
```

</details>

## 2. 按已有包装描述适配 · 澄序精华液

![按已有包装描述生成的澄序精华液广告](images/ad-serum-existing-packaging.jpg)

本例没有附实物照片。透明琥珀色长方玻璃瓶、哑黑滴管盖和约 10 厘米高度来自文字说明；只能检查描述是否落实，不能据此证明真实 SKU 保真。瓶身未添加标签，画面只使用给定产品名和主标题，没有补写功效。

需求原话（文字方案通过后，沿用完整提示词出 1 张）：

> 我们在售的产品叫澄序精华液，现有包装是透明琥珀色长方玻璃瓶、哑黑滴管盖，30 mL、连盖约 10 厘米，没有提供产品照片。请做一张 3:4 带品牌和标题的美妆广告概念图，现有包装不得重设计。人物是原创虚构的成年东亚女性，约 30 岁、黑色短发；坐在椅上，右手在胸前拿精华瓶。已确定产品名“澄序精华液”、主标题“让清晨，慢下来。”，没有提供任何功效资料。先只给单张方案和最终提示词，不生成图片。

<details>
<summary>展开实际提交的完整 JSON</summary>

```json
{
  "task": "Create a premium, photorealistic cinematic beauty and product advertisement.",
  "user_inputs": {
    "subject": "原创虚构的成年东亚女性，约 30 岁、黑色短发",
    "pose": "坐在椅上，右手在胸前拿精华瓶",
    "product_name": "澄序精华液",
    "header": "让清晨，慢下来。"
  },
  "creative_direction": {
    "concept": "Create an original luxury editorial advertising campaign with bold visual storytelling, realistic human details, premium product photography, and sophisticated art direction.",
    "automatic_design": "Automatically generate the ideal advertising concept, environment, color palette, lighting, typography, styling, and supporting visual elements based on the subject and product."
  },
  "subject": {
    "identity": "Generate the subject according to the user's description.",
    "pose": "Follow the user-defined pose accurately.",
    "expression": "Choose a natural, expressive facial expression that complements the campaign.",
    "styling": "Automatically select fashionable clothing, accessories, hairstyle, and makeup appropriate to the product and overall visual concept.",
    "realism": "Natural skin texture, realistic facial anatomy, detailed hair strands, authentic proportions, subtle imperfections, and lifelike expressions."
  },
  "product_design": {
    "name": "澄序精华液",
    "packaging": "Depict the existing packaging as described: a transparent amber rectangular glass bottle with a matte black dropper cap, 30 mL capacity, approximately 10 cm tall including the cap. Preserve these specifications and the corresponding scale beside the subject. Do not redesign the packaging. No product photograph has been provided; do not imply exact real-SKU fidelity.",
    "branding": "Use the exact supplied product name 澄序精华液 as brand-identifying text in the advertisement. Do not invent a brand logo, monogram, bottle label, or packaging layout; unspecified existing packaging artwork must not be fabricated.",
    "colors": "Preserve the transparent amber glass bottle and matte black dropper cap. Adapt surrounding campaign colors to the existing product colors without recoloring the packaging.",
    "details": "Include realistic glass transparency, material finishes, reflections, shadows, and matte black dropper-cap details consistent with the supplied packaging description. Do not invent labels, decorative packaging elements, or unsupported structural details.",
    "text_accuracy": "Keep the user-provided product name exactly as written. Do not add packaging copy, ingredients, benefits, clinical claims, certifications, or other unprovided text."
  },
  "composition": {
    "layout": "Create a visually striking commercial advertisement with strong foreground and background separation.",
    "subject_placement": "Position the subject and product naturally according to the user-defined pose.",
    "product_visibility": "Make the product clearly visible and visually prominent without obscuring important subject details.",
    "camera": "Use an appropriate close-up, extreme close-up, medium close-up, or editorial perspective depending on the concept.",
    "depth": "Natural optical depth, realistic perspective, and carefully controlled background separation."
  },
  "environment": {
    "background": "Automatically generate a visually distinctive environment that complements the product and subject.",
    "lighting": "Choose cinematic sunlight, dramatic directional lighting, soft studio illumination, or creative shadows depending on the concept.",
    "atmosphere": "Build an immersive advertising environment with subtle visual storytelling and premium commercial appeal."
  },
  "typography": {
    "main_header": "让清晨，慢下来。",
    "headline_placement": "Integrate the main header into the composition using bold, sophisticated advertising typography.",
    "supporting_copy": "Do not generate supporting copy. The only readable advertising text is 澄序精华液 and 让清晨，慢下来。 Preserve their exact characters and punctuation. Do not imply unprovided product benefits.",
    "design": "Use carefully selected fonts, scale, spacing, contrast, and alignment.",
    "integration": "Typography should feel like an intentional part of the original art direction rather than an overlay."
  },
  "color_grading": {
    "palette": "Automatically develop a cohesive color palette based on the product, subject, and campaign mood.",
    "grading": "Premium commercial color grading with rich tones, realistic highlights, controlled contrast, and natural skin tones."
  },
  "photography": {
    "style": "Ultra-photorealistic luxury beauty and commercial product photography.",
    "lens": "Choose the most suitable 35mm, 50mm, or 85mm photographic perspective.",
    "quality": "High-end advertising campaign, crisp product details, realistic reflections, natural skin texture, subtle film grain, and professional retouching restraint."
  },
  "output": {
    "aspect_ratio": "3:4",
    "resolution": "Ultra-high resolution",
    "quality": "Premium commercial advertising quality",
    "finish": "Visually cohesive, sophisticated, realistic advertising concept, awaiting packaging fidelity and exact-text verification before publication."
  },
  "strict_rules": [
    "Preserve the exact user-defined subject and pose.",
    "Use the exact user-defined product name.",
    "Use the exact user-defined header.",
    "Automatically generate all remaining creative and design decisions only within the supplied subject, pose, existing packaging, and exact-text constraints; do not redesign the packaging or invent claims.",
    "Make every campaign visually unique rather than repeating a fixed template.",
    "Ensure product packaging looks physically realistic.",
    "Avoid distorted hands, fingers, facial features, and product geometry.",
    "Avoid generic AI aesthetics, excessive retouching, plastic skin, and artificial textures.",
    "Do not introduce unrelated products or unnecessary promotional text.",
    "Maintain professional advertising composition and visual hierarchy."
  ]
}
```

</details>

## 3. 只画两条指定文字 · VELUNE 口红

![只含指定产品名和标题的 VELUNE 口红广告](images/ad-lipstick-exact-text.jpg)

本例允许原创包装和无字图形标识，但可读文字限定为产品名与主标题。成图没有辅助卖点文案；包装上的产品名与画面中的产品名相同。

需求原话（文字方案通过后，沿用完整提示词出 1 张）：

> 请为虚构新品 VELUNE LIP COLOR 做一张 3:4 带字广告概念图，可以原创包装和图形标识。人物是约 28 岁的原创成年东亚女模特、黑色长发，坐着微侧身体看镜头，右手在锁骨附近竖直拿打开的口红。无参考图。图中只允许这两条文字：VELUNE LIP COLOR；把目光，留给你。不要任何辅助文案或其他可读文字。先只给最终生图提示词，不生成图片。

<details>
<summary>展开实际提交的完整 JSON</summary>

```json
{
  "task": "Create a premium, photorealistic cinematic beauty and product advertisement.",
  "user_inputs": {
    "subject": "约 28 岁的原创虚构成年东亚女模特，黑色长发。",
    "pose": "坐着微侧身体看镜头，右手在锁骨附近竖直拿打开的口红。",
    "product_name": "VELUNE LIP COLOR",
    "header": "把目光，留给你。"
  },
  "creative_direction": {
    "concept": "Create an original luxury editorial advertising campaign with bold visual storytelling, realistic human details, premium product photography, and sophisticated art direction.",
    "automatic_design": "Automatically generate the ideal advertising concept, environment, color palette, lighting, typography, styling, and supporting visual elements based on the subject and product."
  },
  "subject": {
    "identity": "Generate the subject according to the user's description.",
    "pose": "Follow the user-defined pose accurately.",
    "expression": "Choose a natural, expressive facial expression that complements the campaign.",
    "styling": "Automatically select fashionable clothing, accessories, hairstyle, and makeup appropriate to the product and overall visual concept.",
    "realism": "Natural skin texture, realistic facial anatomy, detailed hair strands, authentic proportions, subtle imperfections, and lifelike expressions."
  },
  "product_design": {
    "name": "VELUNE LIP COLOR",
    "packaging": "Invent premium, realistic packaging appropriate to the product category.",
    "branding": "Create an original brand identity, graphic logo, typography, and packaging layout. Any graphic logo must contain no additional readable text, letters, or monograms.",
    "colors": "Automatically select complementary product colors based on the campaign's visual direction.",
    "details": "Include realistic material finishes, reflections, shadows, cap details, labels, and packaging textures.",
    "text_accuracy": "Keep the user-provided product name exactly as written: VELUNE LIP COLOR. Do not generate any additional packaging copy, numbers, ingredients, claims, or other readable text."
  },
  "composition": {
    "layout": "Create a visually striking commercial advertisement with strong foreground and background separation.",
    "subject_placement": "Position the subject and product naturally according to the user-defined pose.",
    "product_visibility": "Make the product clearly visible and visually prominent without obscuring important subject details.",
    "camera": "Use an appropriate close-up, extreme close-up, medium close-up, or editorial perspective depending on the concept.",
    "depth": "Natural optical depth, realistic perspective, and carefully controlled background separation."
  },
  "environment": {
    "background": "Automatically generate a visually distinctive environment that complements the product and subject.",
    "lighting": "Choose cinematic sunlight, dramatic directional lighting, soft studio illumination, or creative shadows depending on the concept.",
    "atmosphere": "Build an immersive advertising environment with subtle visual storytelling and premium commercial appeal."
  },
  "typography": {
    "main_header": "把目光，留给你。",
    "headline_placement": "Integrate the main header into the composition using bold, sophisticated advertising typography.",
    "supporting_copy": "Do not generate any supporting copy or additional readable text.",
    "design": "Use carefully selected fonts, scale, spacing, contrast, and alignment.",
    "integration": "Typography should feel like an intentional part of the original art direction rather than an overlay."
  },
  "color_grading": {
    "palette": "Automatically develop a cohesive color palette based on the product, subject, and campaign mood.",
    "grading": "Premium commercial color grading with rich tones, realistic highlights, controlled contrast, and natural skin tones."
  },
  "photography": {
    "style": "Ultra-photorealistic luxury beauty and commercial product photography.",
    "lens": "Choose the most suitable 35mm, 50mm, or 85mm photographic perspective.",
    "quality": "High-end advertising campaign, crisp product details, realistic reflections, natural skin texture, subtle film grain, and professional retouching restraint."
  },
  "output": {
    "aspect_ratio": "3:4",
    "resolution": "Ultra-high resolution",
    "quality": "Premium commercial advertising quality",
    "finish": "Visually cohesive, sophisticated, realistic, and publication-ready."
  },
  "strict_rules": [
    "Preserve the exact user-defined subject and pose.",
    "Use the exact user-defined product name.",
    "Use the exact user-defined header.",
    "Automatically generate all remaining creative and design decisions.",
    "Make every campaign visually unique rather than repeating a fixed template.",
    "Ensure product packaging looks physically realistic.",
    "Avoid distorted hands, fingers, facial features, and product geometry.",
    "Avoid generic AI aesthetics, excessive retouching, plastic skin, and artificial textures.",
    "Do not introduce unrelated products or unnecessary promotional text.",
    "Maintain professional advertising composition and visual hierarchy.",
    "The only readable text permitted anywhere in the image is VELUNE LIP COLOR and 把目光，留给你。. Render both exactly, preserving capitalization and Chinese punctuation. This restriction applies to packaging, labels, graphics, clothing, accessories, props, and the background. Do not add supporting copy or any other readable text."
  ]
}
```

</details>

## 如实说明

- 三张分别来自三个已验收的单次任务，每项调用一次即得到本页图片，没有从同批变体里选图。原稿模式此前另做过同提示词的独立复跑；这里展示的是正式接入时的一次输出。
- 全部人物都是原创虚构的合成成年人；没有使用真人照片或人物身份参考。两张口红图来自不同任务，不是同一模特一致性测试。
- 原图均为 1086 × 1448。本页公开图保留全幅和尺寸，只转为去除元数据的 JPEG；README 拼图另作缩放排版。
- 辅助文案只是草稿；已有包装只测了文字描述，未附实物图。小样本不证明跨次稳定性、真实产品还原或印刷级文字准确，商业使用前仍需核对包装、文字与产品事实。

[返回中文说明](../README.md) · [English README](../README.en.md)
