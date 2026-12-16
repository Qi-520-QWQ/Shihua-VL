# 失败案例 stageb_cma_163125_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_163125（Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 27， (佛道主題畫冊): Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 27, 1200s. China, Southern Song dynasty (1127-1279). Album; ink on paper; painting: 34.1 x ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中坐在高背座具上的人物，头上所戴的物件是什么？请指出它的位置，并依据可辨的轮廓与结构，判断它可能对应哪类传统冠服形制。

## 参考答案（锁定 v0）

坐者头上戴的是一件冠帽，位于画面上部偏左、坐在高背座具的人物头顶。其上部呈近矩形、略倾斜的板状轮廓，下接冠体，侧旁似有细线垂下。依据这些形态，可谨慎判断它可能对应冕冠一类的传统冠制，但不能据此确定具体旒数或等级。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中，坐在高背座具上的人物头上所戴的物件是冠。它位于人物的头顶，呈圆形，有明显的轮廓和结构。根据其形状和结构，可能对应于古代中国的“冕”，通常用于帝王或高阶官员。
