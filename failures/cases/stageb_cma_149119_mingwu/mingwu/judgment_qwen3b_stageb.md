# 失败案例 stageb_cma_149119_mingwu（mingwu）——Qwen2.5-VL-3B-Instruct

- 作品：cma_149119（Sericulture (The Process of Making Silk)，Sericulture (The Process of Making Silk) (耕織圖), early 1200s. Attributed to Liang Kai (Chinese, mid-1100s–early 1200s). Handscroll; ink and color on silk; first ）
- 考生模型：Qwen2.5-VL-3B-Instruct（T4 GPU，bf16；详见 prediction_qwen2_5_vl_3b_stageb.json）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中屋舍的屋顶或支撑构件有哪些可辨认的形制细节？任选一项，指出它是什么、位于何处，并据可见特征判断它可能对应的传统建筑做法。

## 参考答案（锁定 v0）

画面左侧那组敞屋的前沿檐下，可见竖向立柱及其上方的横向构件，柱间呈开敞状态。这一柱梁组合可能表现传统建筑以梁柱承托屋顶的构架做法；仅凭可见轮廓，还不能确认具体的梁架或节点形式。

## Qwen2.5-VL-3B 回答（全文见 prediction_qwen2_5_vl_3b_stageb.json）

画面中屋舍的屋顶或支撑构件有飞檐翘角的细节。这种形制常见于传统中式建筑，尤其是古代宫殿、庙宇等重要建筑。飞檐翘角不仅美观，还能有效排水，防止雨水积聚在屋顶上。根据可见特征，这种设计通常采用木结构，通过榫卯连接，形成稳固的结构。
