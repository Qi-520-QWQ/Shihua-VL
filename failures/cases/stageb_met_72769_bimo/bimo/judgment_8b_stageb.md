# 失败案例 stageb_met_72769_bimo（bimo）——InternVL2.5-8B

- 作品：met_72769（Rice Culture, or Sowing and Reaping，Unidentified artist）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物轮廓与成片植株在用线和墨色处理上有何不同？请依据可见细节作答，难以辨识的部分可答“无法判断”。

## 参考答案（锁定 v0）

人物轮廓主要以清楚的细线勾出，衣身内部用线较疏，色调较浅。成片植株则用密集、反复排列的细长线条表现，线条彼此交错，整体墨色显得比人物衣身更深。具体的染墨次数仅凭此图无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

在这幅画中，人物轮廓与成片植株在用线和墨色处理上有明显不同：

1. **人物轮廓**：
   - 使用较为细腻的线条勾勒，线条较为清晰、流畅，强调人物的形态和动态。
   - 墨色较为浓重，特别是在人物衣物的描绘上，墨色层次分明，表现出衣物的质感和褶皱。

2. **成片植株**：
   - 使用较为简练的线条，线条较为粗放，强调整体的形态和结构。
   - 墨色较为淡雅，呈现出一种朦胧的效果，与背景融为一体，突出自然环境的氛围。

这种处理方式使得人物在画面中更加突出，而植物则更多地作为背景，营造出一种和谐的视觉效果。
