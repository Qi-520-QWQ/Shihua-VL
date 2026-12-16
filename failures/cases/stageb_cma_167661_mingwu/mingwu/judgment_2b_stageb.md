# 失败案例 stageb_cma_167661_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_167661（Shakyamuni Triad: Buddha Attended by Manjushri and Samantabhadra，Shakyamuni Triad: Buddha Attended by Manjushri and Samantabhadra (釋迦三尊：釋迦摩尼與文殊菩薩普賢菩薩), late 1300s. China, Fuzhou, Fujian）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

两侧画幅中主像下方的动物分别是什么？请说明各自的位置、可辨特征，以及它们指向何种图像传统。

## 参考答案（锁定 v0）

按观者视角，左侧画幅主像下方是象，长鼻和粗壮的腿足可辨。右侧画幅主像下方是狮，头颈部的鬃毛与足爪可辨。左幅对应普贤乘象，右幅对应文殊乘狮，体现佛教菩萨坐骑的图像传统。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

这幅画展示了两侧画幅中主像下方的动物，它们分别是：

1. 左侧：一只狮子。
   - 位置：位于主像的下方，靠近左侧边缘。
   - 可辨特征：狮子的头部和前爪。
   - 图像传统：狮子在东亚文化中常被视为力量和保护的象征，常见于佛教题材的艺术作品中。

2. 右侧：一只狮子。
   - 位置：位于主像的下方，靠近右侧边缘。
   - 可辨特征：狮子的头部和前爪。
   - 图像传统：与左侧狮子相似，狮子在佛教艺术中也常作为护法神出现，象征力量和保护。

这两只狮子指向了佛教图像中的护法形象，常见于描绘佛祖或菩萨的静谧场景中，以守护和保护。
