# 失败案例 stageb_cma_163132_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_163132（Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 33， (佛道主題畫冊): Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 33, 1200s. China, Southern Song dynasty (1127-1279). Album; ink on paper; painting: 34.1 x ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中带有横向伸出部分的冠帽是什么？请选择一例指出其位置，并结合外形细节说明它与何种传统冠服形制有关。

## 参考答案（锁定 v0）

画面中央端坐者所戴冠帽有向两侧横向伸出的长翅，右翅尤长、细直；右前方俯身持卷的官员亦戴同式长翅帽。此形与宋代官员的长翅幞头相合。但馆方描述为整册概述、未逐叶命名本叶冠帽，故只作形制相合之说，不作馆方定名；中央端坐者所戴亦非前后垂珠串的冕冠。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的横向伸出部分的冠帽位于画面右侧，靠近中央人物的位置。这种冠帽外形宽大，有明显的横向延伸部分，与古代的“方山冠”形制相似。方山冠是古代中国的一种冠服，通常用于皇帝或高官，其特点是顶部平坦，四周有明显的檐角，象征着权威和尊贵。
