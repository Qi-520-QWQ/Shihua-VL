# 失败案例 stageb_cma_136463_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_136463（Chrysanthemums and Cabbage，Chrysanthemums and Cabbage (菊花白菜圖), c. 1486 or before. Tao Cheng (Chinese, active c. 1471–after 1502). Handscroll; ink and slight color on paper; overall: 28.6 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中叶片宽大、聚拢成簇的植物是什么，位于画面何处？请结合叶形与生长姿态说明辨认依据，并指出它可联系何种物产描绘传统。

## 参考答案（锁定 v0）

画中宽叶成簇的植物是白菜，位于长卷中部偏左的第二段画心，即右侧菊竹石画段的左方。其叶片宽大，在近地面处聚拢成簇并向外展开，这些叶形与生长姿态是辨认的可见依据。从题材上可联系以日常菜蔬为对象的物产描绘传统，但不能据此确定具体地域或流派。馆方说明第二段多数题诗表达对贫者的同情，白菜是其粗淡饭食的主要食材，因此这一菜蔬描绘可与民生关怀相联系。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中叶片宽大、聚拢成簇的植物是菊花。它位于画面的右侧，靠近中部位置。辨认依据是叶片的形状和生长姿态，这些叶片宽大、呈椭圆形，并且聚拢成簇，这是菊花的典型特征。菊花在中国传统文化中常与重阳节联系在一起，象征着高洁和长寿。
