# 失败案例 stageb_cma_150901_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_150901（Li Tieguai; Liu Haichan，Li Tieguai; Liu Haichan (李鐵拐; 劉海蟾), 1300s. China, Yuan dynasty (1271-1368). Pair of hanging scrolls; ink and color on silk; overall: 106 x 38.6 cm (41 3/4 x 15 ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

左幅人物身侧向下延伸的长形物件是什么？请指出它在画面中的具体位置、可辨认的形制细节，以及可能关联的传统人物图像类型。

## 参考答案（锁定 v0）

这件长形物是铁拐，也可称铁杖。它位于左幅人物身体的画面左侧，上部由人物握持，细长、近直的杖身沿腿侧向下延至足旁。结合馆方对人物和铁拐的说明，这一持拐形象可联系到道教仙人李铁拐的传统人物图像。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

左幅人物身侧向下延伸的长形物件是一根拐杖。它位于人物左侧，向下延伸，从右肩到手腕。这根拐杖是传统人物图像中常见的道具，可能关联着武士或道士等传统人物类型。
