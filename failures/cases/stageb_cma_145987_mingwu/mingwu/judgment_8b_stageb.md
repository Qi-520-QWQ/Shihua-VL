# 失败案例 stageb_cma_145987_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_145987（Clouds Visiting a Mountain Retreat，Clouds Visiting a Mountain Retreat (雲山圖), 1633. Tao Hong (Chinese, active c. 1610–1640). Hanging scroll; ink on silk; painting: 176.4 x 101 cm (69 7/16 x 39 3/4）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物脚下、跨越水面的构筑物是什么，位于画面何处？请依据其支撑与边缘结构的可见细节，说明它指向何种传统形制。

## 参考答案（锁定 v0）

人物脚下是一座跨越水面的桥，位于画面左下方近景。桥面下可见细长的竖向支柱，边缘有栏柱和横栏，未见拱券。依据这些可见细节，其形制更接近传统的有栏木构梁桥（木平桥）。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的构筑物是桥梁，位于画面的左下方。它跨越一条小溪，桥面由木板铺成，两侧有栏杆。这种桥梁传统上称为“廊桥”，常见于中国古代山水画中，通常用于连接河流两岸，具有实用和观赏双重功能。
