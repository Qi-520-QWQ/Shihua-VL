# 失败案例 stageb_cma_147927_bimo（bimo）——InternVL2.5-8B

- 作品：cma_147927（Portrait of Priest Dazhi (1048–1116), Master of Law，Portrait of Priest Dazhi (1048–1116), Master of Law (大智律師元照像), 1100s. Inscribed by Liu Tao (Chinese, late 1000s–early  1100s). Hanging scroll; ink and light col）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物面部、手部与衣袍的用线和墨色处理有何异同？请结合可见细节作答，难以辨认之处可答“无法判断”。

## 参考答案（锁定 v0）

面部和手部整体偏浅，轮廓及可见的五官、手指线痕较细；衣袍则以大面积深色为主，外缘、领口和袖口较清楚，内部褶线在暗色中隐约可见。三处均借助线条交代形体，但面、手的细线浅色与衣袍的深色块面形成对比。五官、手指的具体运笔变化及衣袍墨色的细微层次，在这张图中无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画作中，人物面部、手部与衣袍的用线和墨色处理有明显差异。

1. **面部**：面部线条较为细腻，墨色较淡，显得柔和。这种处理方式使得面部表情更加温和，与整体画风协调。

2. **手部**：手部的线条同样细腻，但墨色稍重，细节处理更为精细。这种处理方式突出了手部的动作和姿态，增加了画面的生动感。

3. **衣袍**：衣袍的线条较为粗犷，墨色较深，显得厚重。这种处理方式强调了衣袍的质感和层次感，与面部和手部的细腻形成对比。

总体来看，这幅画作通过不同部位用线和墨色的处理，突出了人物的不同特征，使得画面更加丰富和有层次感。
