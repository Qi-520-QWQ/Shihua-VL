# 失败案例 stageb_cma_149119_mingwu（mingwu）——Qwen2.5-VL-7B-Instruct

- 作品：cma_149119（Sericulture (The Process of Making Silk)，Sericulture (The Process of Making Silk) (耕織圖), early 1200s. Attributed to Liang Kai (Chinese, mid-1100s–early 1200s). Handscroll; ink and color on silk; first ）
- 考生模型：Qwen2.5-VL-7B-Instruct（T4 GPU，4bit；详见 prediction_qwen2_5_vl_7b_stageb.json）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中屋舍的屋顶或支撑构件有哪些可辨认的形制细节？任选一项，指出它是什么、位于何处，并据可见特征判断它可能对应的传统建筑做法。

## 参考答案（锁定 v0）

画面左侧那组敞屋的前沿檐下，可见竖向立柱及其上方的横向构件，柱间呈开敞状态。这一柱梁组合可能表现传统建筑以梁柱承托屋顶的构架做法；仅凭可见轮廓，还不能确认具体的梁架或节点形式。

## Qwen2.5-VL-7B 回答（全文见 prediction_qwen2_5_vl_7b_stageb.json）

画面中的屋舍屋顶为典型的中国传统建筑形式，具有明显的飞檐翘角，这是为了排水和装饰而设计的。支撑构件是柱子，它们支撑着屋顶，形成一个开放式的结构。具体来说，飞檐翘角位于屋檐处，而柱子则贯穿整个建筑结构，支撑着屋顶。这些特征表明该建筑可能采用了传统的木构架结构，常见于中国古代的宫殿、寺庙和民居建筑中。
