# 失败案例 stageb_cma_135953_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_135953（Greeting the Spring，Greeting the Spring (迎春圖), 1600. Wu Bin (Chinese, active c. 1591–1626). Handscroll; ink and light color on paper; image: 34.3 x 252.8 cm (13 1/2 x 99 1/2 in.); ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中横跨水道的构筑物是什么，位于何处？请依据可见构件，说明它对应哪类传统建筑形制。

## 参考答案（锁定 v0）

横跨水道的构筑物是一座带顶盖的桥，位于画面右侧偏下的近岸水道上。桥面上可见立柱及其上覆盖的屋顶，形成有顶的通行廊道，据此可辨为传统廊桥的形制。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画中的横跨水道的构筑物是一座桥梁。它位于画面的中部偏左位置，连接两岸。桥梁的可见构件包括桥墩和桥面，桥墩上有明显的石雕装饰。

依据可见构件，这座桥梁对应的是中国传统建筑中的“石桥”或“拱桥”。这类桥梁通常采用石材建造，具有坚固耐用的特点，常见于古代山水画中，用于连接河流两岸，方便行人和车辆通行。
