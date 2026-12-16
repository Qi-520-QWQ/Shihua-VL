# 失败案例 stageb_cma_130497_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_130497（Fish and Rocks，Fish and Rocks (魚石圖), mid- to late 1600s. Bada Shanren (Chinese, 1626–1705). Handscroll; ink on paper; painting: 29.6 x ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中以少量线条描出的较小横向物象是什么？请指出其位置与辨认细节，并说明它与哪类传统题材或形制相关。

## 参考答案（锁定 v0）

较小的横向物象是一尾鱼，位于画面中部偏下、左侧浓墨石块与中央勾勒大石之间的留白处。鱼头向右、尾向左，简略的鱼身轮廓、头部眼点和尾鳍是辨认依据。它与岩石相配，属于花鸟画中的鱼石题材，本件呈横向手卷形制。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中以少量线条描出的较小横向物象是几条小鱼。它们位于画面下方偏左的位置，呈现出跃动的姿态，与鱼鳞的细致纹理和游动特性相符。这些小鱼与水禽题材相关，体现了传统中国画中的鱼鸟相映成趣的主题。
