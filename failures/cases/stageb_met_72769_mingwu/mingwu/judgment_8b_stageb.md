# 失败案例 stageb_met_72769_mingwu（mingwu）——InternVL2.5-8B

- 作品：met_72769（Rice Culture, or Sowing and Reaping，Unidentified artist）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中由多人共同操作、带有长斜槽的装置是什么？请指出它在画面中的位置，并依据可见结构判断它属于何种传统器具形制。

## 参考答案（锁定 v0）

从可见结构看，这应是一架脚踏式翻车（龙骨水车），属于链板式提水器具。它位于画面中下部，操作部分在敞口立柱架下的农人脚边，长斜槽向右下方伸出。多人共同踩踏操作、斜槽内连续排列的板状构件，是判断其形制的主要可见依据。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的装置是水车。它在画面中位于右侧，靠近河流的位置。水车是一种传统的水力机械，用于将水从低处提升到高处，常用于灌溉。其结构包括一个带有长斜槽的轮子，通过水流驱动旋转，从而带动装置工作。
