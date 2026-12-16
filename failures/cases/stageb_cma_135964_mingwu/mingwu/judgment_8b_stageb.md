# 失败案例 stageb_cma_135964_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_135964（River and Mountains on a Clear Autumn Day，River and Mountains on a Clear Autumn Day (江山秋霽圖), c. 1624–27. Dong Qichang (Chinese, 1555–1636). Handscroll; ink on Korean paper; painting only: 38 x 136.8 cm ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面右下方树丛间，带有斜向顶线的低矮物象是什么？请指出其具体位置，并根据轮廓细节说明它指向何种传统建筑形制。

## 参考答案（锁定 v0）

画面右下方坡地树丛间有一极小淡色物象，顶线斜向，疑为一座茅屋。物象尺度极小，屋顶形制与是否为建筑均无法确认；馆方描述未提及此物。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画面右下方树丛间，带有斜向顶线的低矮物象是亭子。具体位置在右下角树丛之间，可以看到其屋顶的轮廓，呈现出典型的歇山顶形制。
