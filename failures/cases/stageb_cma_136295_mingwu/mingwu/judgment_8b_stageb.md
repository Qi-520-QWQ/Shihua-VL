# 失败案例 stageb_cma_136295_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_136295（Three Horses and Four Grooms，Three Horses and Four Grooms (三駿圖), c. 1320s. Ren Renfa (Chinese, 1254–1328). Handscroll; ink and color on silk; paintin）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中由人物握持、与动物头部相连的细长物件是什么？请指出它在画面中的具体位置，并依据连接方式说明其器具形制或相关的驭畜传统。

## 参考答案（锁定 v0）

这是牵马用的缰绳（牵引绳）。它位于画面右半部的马头与马夫手之间，最右侧深色马口鼻前下垂的细弧线接向其右前方红衣马夫的手。其形制是细长、可弯垂的绳索，一端连接马头，另一端由人握持，体现以绳缰牵领马匹的方式；不能仅凭这一连接判定具体马衔类型或某一特定的驭畜传统。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的细长物件是缰绳。它位于画面中人物的右手，与马匹的头部相连。缰绳是一种用于控制和引导马匹的器具，通过连接马嚼子和缰绳，骑手可以控制马匹的方向和速度。这种缰绳在古代中国绘画中常见，反映了当时驾驭马匹的传统方式。
