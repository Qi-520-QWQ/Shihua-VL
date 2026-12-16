# 失败案例 stageb_cma_139746_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_139746（Bamboo, Rocks, and Lonely Orchids，Bamboo, Rocks, and Lonely Orchids (竹石幽蘭圖), 1271–1368. Zhao Mengfu (Chinese, 1254–1322). Handscroll; ink on paper; mounte）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

绘画部分中，枝端成簇生长、叶形尖长的植物是什么？请说明它在画面中的位置、辨认依据，以及其外形或与邻近物象的组合指向何种传统题材或造型惯例。

## 参考答案（锁定 v0）

这是竹，位于长卷右端的小幅画心中，与石、兰草相配。辨认依据是叶片狭长而尖，并在细枝末端成簇展开。这种竹、石、兰的组合可联系“竹石幽兰”一类文人题材；馆方将竹、兰与士大夫德性相联系，并将竹弯而不折解释为正直、坚忍与忠诚的象征。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

绘画部分中，枝端成簇生长、叶形尖长的植物是竹子。它在画面中的位置位于右侧，依据是画作右侧的竖幅题字，提到“竹石”。其外形或与邻近物象的组合指向中国传统题材或造型惯例，即以植物为主题的文人画常见元素。
