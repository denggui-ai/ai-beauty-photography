# 案例：三款带字广告 · 香水、腮红与眼影

使用 v0.2.0 的完整原稿模式：每款只提供人物、姿势、产品名和主标题四项，其他创意与版式交给模型自动设计。本组均为虚构产品概念，允许原创包装和辅助文案草稿。

三款各生成 1 张，全部 3:4、1086 × 1448，没有参考图、重抽或修图。这里同时公开三张成图、四项输入和实际提交的完整 JSON，方便复用。公开图片只转为去元数据 JPEG，保留全幅与原尺寸。

| 案例 | 产品名 | 指定标题 | 完整提示词 |
|---|---|---|---|
| 香水 | 风屿香水 | 让风，记住你。 | [JSON](prompts/ad-fragrance-wind-isle.json) |
| 腮红 | 映桃腮红 | 把春天，轻轻拍上。 | [JSON](prompts/ad-blush-spring.json) |
| 眼影 | 夜棱眼影 | 今夜，目光有锋芒。 | [JSON](prompts/ad-eyeshadow-night.json) |

## 1. 风屿香水 · 让风，记住你。

![风屿香水 · 让风，记住你。](images/ad-fragrance-wind-isle.jpg)

海岸、暖金色日光与被风扬起的浅色织物，产品与人物在前景形成清楚的关系。

四项输入：

```json
{
  "subject": "An original fictional adult Black female beauty model, approximately 32 years old, with deep brown skin, dark brown eyes, high cheekbones, and close-cropped natural black curls.",
  "pose": "She stands with her torso turned three-quarters and her face turned toward the camera. Her right hand holds a capped perfume bottle at the lower chest with its front facing the camera. Her left arm rests naturally at her side.",
  "product_name": "风屿香水",
  "header": "让风，记住你。"
}
```

[下载实际提交的完整 JSON](prompts/ad-fragrance-wind-isle.json)。这份文件与生图工具收到的文本逐字节一致，未在案例整理时重写。

额外生成了 WIND ISLE、EAU DE PARFUM 及「以风为引，留住独特的你。」；它们是模型自动拟写的概念内容。

## 2. 映桃腮红 · 把春天，轻轻拍上。

![映桃腮红 · 把春天，轻轻拍上。](images/ad-blush-spring.jpg)

粉色花枝、自然日光和腮红颜色相互呼应，打开的粉盒与外包装均可见。

四项输入：

```json
{
  "subject": "An original fictional adult East Asian female beauty model, approximately 27 years old, with medium-light warm skin, dark brown almond-shaped eyes, softly rounded cheeks, and a straight chin-length black bob.",
  "pose": "She sits upright with relaxed shoulders and looks toward the camera. Her left hand holds an open blush compact beside her upper chest with the powder pan facing the camera. Her right hand rests naturally on her lap.",
  "product_name": "映桃腮红",
  "header": "把春天，轻轻拍上。"
}
```

[下载实际提交的完整 JSON](prompts/ad-blush-spring.json)。这份文件与生图工具收到的文本逐字节一致，未在案例整理时重写。

额外生成了「花间语」、HUAJIANYU、「自然红润 · 如春上妆」以及 ® 符号。这些均来自模型，未核验品牌名称或注册状态；不能把 ® 当成已注册的事实。

## 3. 夜棱眼影 · 今夜，目光有锋芒。

![夜棱眼影 · 今夜，目光有锋芒。](images/ad-eyeshadow-night.jpg)

城市夜景、铜红色头发和深色金属光泽服装形成晚宴氛围，打开的九色眼影盘清楚可见。

四项输入：

```json
{
  "subject": "An original fictional adult female beauty model, approximately 30 years old, with fair warm skin, light hazel eyes, strong arched eyebrows, defined cheekbones, and copper-red hair swept back.",
  "pose": "She stands in a relaxed three-quarter pose and looks directly at the camera. Her left hand holds an open eyeshadow palette beside her shoulder with the pans facing the camera. Her right hand rests naturally on her hip.",
  "product_name": "夜棱眼影",
  "header": "今夜，目光有锋芒。"
}
```

[下载实际提交的完整 JSON](prompts/ad-eyeshadow-night.json)。这份文件与生图工具收到的文本逐字节一致，未在案例整理时重写。

额外生成了 VELORÉ BEAUTY 和「深邃显色 · 立体绽放」；新增品牌与卖点文字均为概念草稿。

## 检查与使用说明

- 作者逐张目检了产品名、主标题、手部与产品接触、画幅和整体效果：指定名字与标题可见，未发现明确严重的可见解剖错误。模特都是原创虚构成年人，没有使用真人身份参考。
- 本组只记录三个单次结果，未测试跨次稳定性、真实商品包装还原或印刷级文字准确。画面属于广告概念案例，辅助文案不是已确认的产品功效。
- 所有额外品牌、英文副名、文案和符号由原稿模式自动拟写，未核验名称独占性或商标状态。使用自己的商品时，需逐项替换和核对。
- 需要只出现产品名与标题时，可使用[限定文字适配案例](ad-concepts.md)的写法；需要无字摄影时，使用默认摄影路线。

[三种广告用法](ad-concepts.md) · [返回中文说明](../README.md) · [English README](../README.en.md)
