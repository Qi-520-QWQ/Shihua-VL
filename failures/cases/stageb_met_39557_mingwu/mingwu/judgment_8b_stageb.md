# 失败案例 stageb_met_39557_mingwu（mingwu）——InternVL2.5-8B

- 作品：met_39557（Wooded Mountains at Dusk，Kuncan）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中林木间可辨认的人工构筑物是什么？请指出其位置，并结合可见的外形与结构，说明它体现了何种传统建筑形制。

## 参考答案（锁定 v0）

林木间可辨的是一处小型屋宇，位于画面中下部偏左的树丛中。它有倾斜的屋顶和外伸的檐口，檐下可见竖直支撑，外形呈传统中式的亭屋状。枝叶遮住了部分结构，因此不宜进一步确定具体顶式或建筑用途。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的林木间可辨认的人工构筑物是一座亭子。它位于画面的中上部，靠近山崖的位置。亭子的外形呈方形，有明显的柱子和屋顶，屋顶为歇山顶结构，这种建筑形式常见于中国传统园林中，用于供人休憩和观赏风景。
