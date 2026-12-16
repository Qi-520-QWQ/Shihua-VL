# 失败案例 stageb_cma_145987_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_145987（Clouds Visiting a Mountain Retreat，Clouds Visiting a Mountain Retreat (雲山圖), 1633. Tao Hong (Chinese, active c. 1610–1640). Hanging scroll; ink on silk; painting: 176.4 x 101 cm (69 7/16 x 39 3/4）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：rater_a正确：预测将桥的位置说成“画面中下方、横跨画面中央”，与参考相矛盾（桥位于画面左下方近景）；且编造“桥墩”结构，参考为桥面下细长的竖向支柱。

## 题干

画中人物脚下、跨越水面的构筑物是什么，位于画面何处？请依据其支撑与边缘结构的可见细节，说明它指向何种传统形制。

## 参考答案（锁定 v0）

人物脚下是一座跨越水面的桥，位于画面左下方近景。桥面下可见细长的竖向支柱，边缘有栏柱和横栏，未见拱券。依据这些可见细节，其形制更接近传统的有栏木构梁桥（木平桥）。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中人物脚下是桥，跨越水面的构筑物是桥。桥位于画面的中下方，跨越画面中央靠左的位置。桥的支撑结构由桥墩和桥身组成，桥身横跨画面中央。桥的样式指向中国传统的桥梁形制。
