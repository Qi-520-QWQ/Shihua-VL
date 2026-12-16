# 失败案例 stageb_cma_135953_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_135953（Greeting the Spring，Greeting the Spring (迎春圖), 1600. Wu Bin (Chinese, active c. 1591–1626). Handscroll; ink and light color on paper; image: 34.3 x 252.8 cm (13 1/2 x 99 1/2 in.); ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中横跨水道的构筑物是什么，位于何处？请依据可见构件，说明它对应哪类传统建筑形制。

## 参考答案（锁定 v0）

横跨水道的构筑物是一座带顶盖的桥，位于画面右侧偏下的近岸水道上。桥面上可见立柱及其上覆盖的屋顶，形成有顶的通行廊道，据此可辨为传统廊桥的形制。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面中横跨水道的构筑物是桥梁。它位于画面中央偏左的位置，连通两岸的村庄。依据画中的构件，它对应典型的江南桥梁形制，如小拱桥或石桥，具有典型的江南水乡风貌。
