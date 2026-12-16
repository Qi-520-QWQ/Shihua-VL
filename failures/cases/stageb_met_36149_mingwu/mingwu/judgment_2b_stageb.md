# 失败案例 stageb_met_36149_mingwu（mingwu）——InternVL2.5-2B

- 作品：met_36149（Mist and Rain in Helin，Pan Simu）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中树丛旁由细线勾出的成组物象是什么，位于画面的何处？请依据轮廓、构件或组合关系，判断它们指向何种传统形制。

## 参考答案（锁定 v0）

树丛旁由细线勾出的物象是一组屋舍，位于画面下部偏右。斜向屋顶轮廓、檐线及下接的竖线组成相邻的屋宇，指向传统坡顶建筑的组群。按馆方描述，画题所称的地点“鹤林”为寺院，故这组屋舍也可理解为寺院建筑的简略描绘，但不能据此认定具体殿宇或精确的屋顶式样。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面中树丛旁由细线勾出的成组物象是几棵树和一座塔。它们位于画面的下半部分，靠近左侧。这些物象勾线细腻，属于典型的传统山水画形制。
