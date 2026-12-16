# 失败案例 stageb_cma_136463_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_136463（Chrysanthemums and Cabbage，Chrysanthemums and Cabbage (菊花白菜圖), c. 1486 or before. Tao Cheng (Chinese, active c. 1471–after 1502). Handscroll; ink and slight color on paper; overall: 28.6 ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中叶片宽大、聚拢成簇的植物是什么，位于画面何处？请结合叶形与生长姿态说明辨认依据，并指出它可联系何种物产描绘传统。

## 参考答案（锁定 v0）

画中宽叶成簇的植物是白菜，位于长卷中部偏左的第二段画心，即右侧菊竹石画段的左方。其叶片宽大，在近地面处聚拢成簇并向外展开，这些叶形与生长姿态是辨认的可见依据。从题材上可联系以日常菜蔬为对象的物产描绘传统，但不能据此确定具体地域或流派。馆方说明第二段多数题诗表达对贫者的同情，白菜是其粗淡饭食的主要食材，因此这一菜蔬描绘可与民生关怀相联系。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中叶片宽大、聚拢成簇的植物是菊花。位于画面右侧中部偏上位置。辨认依据是叶形与生长姿态，它们与传统的花卉绘画中的菊花形象相符。这可能与陶渊明的《菊花赋》有关，该赋描绘了菊花的形态和气质。
