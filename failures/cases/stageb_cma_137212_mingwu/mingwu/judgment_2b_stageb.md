# 失败案例 stageb_cma_137212_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_137212（Landscapes after Various Styles of Old Masters，Landscapes after Various Styles of Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中横跨水面的细长构筑物是什么，位于何处？请依据其轮廓、支撑等可见细节，说明它可能属于何种传统形制。

## 参考答案（锁定 v0）

这是一座横跨水面的桥，位于画面下部偏左的前景。桥身轮廓细长，桥面大体平直，下方可见多道竖向的柱状支撑线条。依据这些可见特征，它可能属于柱桩承托的传统梁式平桥，具体材质不能仅凭此图确认。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中横跨水面的细长构筑物是桥梁。它位于画面的中央偏右位置，跨越了一条宽阔的河流。根据其轮廓和支撑结构，它可能属于梁桥或廊桥的传统形制，通常用于连接两岸并允许行人或车辆通行。
