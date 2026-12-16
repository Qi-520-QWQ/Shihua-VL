# 失败案例 stageb_cma_147930_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_147930（Birds Gather under the Spring Willow，Birds Gather under the Spring Willow (春柳聚禽圖), late 1400s–early 1500. Yin Hong (Chinese, c. 1430-c. 1500). Hanging scroll, ink and color on silk; painting: 240 x）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下半部带孔洞、轮廓曲折的块状物是什么，具体位于何处？请结合外形细节，说明它可能指向何种传统赏玩或造景形制。

## 参考答案（锁定 v0）

依据不足，无法确认

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画面下半部带孔洞、轮廓曲折的块状物是一块太湖石。它位于画面中央偏下的位置，周围有花草和鸟禽。

太湖石是中国传统园林中常见的造景元素，因其自然形成的孔洞和曲折轮廓，常被用于假山、盆景等景观设计中，以增加自然美感和层次感。
