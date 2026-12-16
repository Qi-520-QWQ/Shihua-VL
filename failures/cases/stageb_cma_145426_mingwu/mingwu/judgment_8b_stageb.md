# 失败案例 stageb_cma_145426_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_145426（River Village in a Rainstorm，River Village in a Rainstorm (江村風雨圖), c. 1480–1507. Lu Wenying (Chinese). Hanging scroll; ink and slight color on silk; painting: 170.5 x 103.4 cm (67 1/8 x 40 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面右下临水屋舍的屋顶或支撑部分有哪些可辨认的形制细节？请选择一项，说明它是什么、位于何处，并据此指出相关的传统建筑形制。

## 参考答案（锁定 v0）

画面右下临水处有一组屋舍，建于临水石台之上：屋顶为瓦覆坡顶，瓦垄清晰，木柱支撑，格窗可见；屋前水中有礁石，水边另有戴笠小人物。屋顶形制为单坡/人字形瓦顶，无法确认为歇山顶；檐下未见成组斗拱，亦无法确认为吊脚楼。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画面右下临水屋舍的屋顶有明显的飞檐翘角，这是中国传统建筑中常见的细节。这种形制通常出现在宫殿、庙宇和传统民居的屋顶上，用于增加建筑的美观和排水功能。
