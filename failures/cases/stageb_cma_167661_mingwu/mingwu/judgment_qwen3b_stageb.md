# 失败案例 stageb_cma_167661_mingwu（mingwu）——Qwen2.5-VL-3B-Instruct

- 作品：cma_167661（Shakyamuni Triad: Buddha Attended by Manjushri and Samantabhadra，Shakyamuni Triad: Buddha Attended by Manjushri and Samantabhadra (釋迦三尊：釋迦摩尼與文殊菩薩普賢菩薩), late 1300s. China, Fuzhou, Fujian）
- 考生模型：Qwen2.5-VL-3B-Instruct（T4 GPU，bf16；详见 prediction_qwen2_5_vl_3b_stageb.json）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

两侧画幅中主像下方的动物分别是什么？请说明各自的位置、可辨特征，以及它们指向何种图像传统。

## 参考答案（锁定 v0）

按观者视角，左侧画幅主像下方是象，长鼻和粗壮的腿足可辨。右侧画幅主像下方是狮，头颈部的鬃毛与足爪可辨。左幅对应普贤乘象，右幅对应文殊乘狮，体现佛教菩萨坐骑的图像传统。

## Qwen2.5-VL-3B 回答（全文见 prediction_qwen2_5_vl_3b_stageb.json）

左侧画幅中主像下方的动物是大象，右侧画幅中主像下方的动物是狮子。大象通常象征着智慧和力量，在佛教艺术中常见于护法神的形象中，而狮子则常被视为勇猛和正义的象征，与佛教中的护法神形象相关联。
