# 失败案例 stageb_cma_141186_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_141186（Old Pine Tree，Old Pine Tree (畫松圖), late 1530s. Wen Zhengming (Chinese, 1470–1559). Handscroll; ink on paper; painting: 28 x 139.3 cm (11 x 54 13/16 in.); overall: 29.3 x 596.）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测将树木位置断言为“主要分布在中央和右侧”，与参考“粗壮盘曲树干在左部至中部”相矛盾（同 2B 线 147906_mingwu 位置误判先例）；遗漏藤蔓、龙喻图式、题诗只扣 strict。

## 题干

画中所绘的是何种树木？请指出支持辨认的细节及其画面位置，并说明这些特征与哪种传统树木造型图式相联系。

## 参考答案（锁定 v0）

画中所绘是一株虬曲、缠藤的老松。左部至中部可见粗壮而盘曲的树干及缠绕的藤蔓，中部和右半部枝梢可见成簇的细长针叶，其中针叶是辨认松树的重要细节。这些盘曲干枝与须状针叶可联系到以龙形喻松的传统老松造型图式；馆方所引题诗“龙须如戟林”也支持这种联想。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的树木是松树。支持辨认的细节包括：

1. **树干和树枝**：树干粗壮，有明显的纹理，树枝向外延展，呈现出松树特有的扭曲和弯曲形态。
2. **针叶**：树叶呈针状，密集地分布在树枝上，这是松树的典型特征。
3. **画面位置**：树木主要分布在画面的中央和右侧，占据了大部分空间，突显了其重要性。

这些特征与传统松树造型图式相联系，松树在中国传统文化中象征着坚韧和长寿，常用于表现自然景观和文人画中的意境。
