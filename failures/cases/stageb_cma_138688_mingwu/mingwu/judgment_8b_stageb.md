# 失败案例 stageb_cma_138688_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_138688（Zhao Mengfu Writing the Heart (Hridaya) Sutra in Exchange for Tea，Zhao Mengfu Writing the Heart (Hridaya) Sutra in Exchange for Tea, 1542–43. Qiu Ying (Chinese, 1494–1552). Handscroll; i）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测称桌子“四条腿支撑”且“可能用于放置茶具、书籍或其他日常用品”，前者为参考未言明的具体结构断言，后者与参考“执笔、铺纸、砚墨水滴的书写情境”不符；遗漏手卷右部、纸与砚墨水滴、文房书案定性只扣 strict。

## 题干

请辨认树下人物身前的一件器物，说明它是什么、位于画面何处，并结合外形与使用情境判断它指向哪种传统器用形制。

## 参考答案（锁定 v0）

树下执笔人物身前的是一张书写用的桌案，位于手卷右部的林间人物场景中。案面横向展开，人物面前铺着纸，案上有砚、墨条和小水滴。结合案面外形与执笔、铺纸的使用情境，可将它理解为传统的文房书案或案几一类。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

在这幅画中，树下人物身前有一件器物，位于画面中间偏右的位置。这件器物是一个长方形的桌子，上面摆放着一些物品。结合外形与使用情境，它指向传统的中式桌子形制。

1. **位置**：位于画面中间偏右，树下人物身前。
2. **外形**：长方形，四条腿支撑，桌面平整。
3. **使用情境**：桌上有物品，可能用于放置茶具、书籍或其他日常用品。

这种桌子常见于古代文人雅士的聚会或日常使用，符合传统中式家具的风格。
