# 失败案例 stageb_cma_137203_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_137203（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中内部可见人影的建筑是什么，位于何处？请结合屋顶轮廓、开口与围合方式，判断它可能对应哪种传统建筑形制。

## 参考答案（锁定 v0）

可见人影的是画面左下方、崖脚枯树旁临水的一座低矮亭屋。屋顶轮廓横长而有斜坡，檐下柱框之间留有较大的开口，局部围板使屋身呈半围合状态。结合这些可见特征，它可能对应茅亭或临水小榭一类的半敞开建筑，不宜进一步确定具体的屋顶类型。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面中内部可见人影的建筑是茅屋。它位于画面下方偏左的位置，通过屋顶的轮廓、开口的形状与围合的方式，可以推测其可能对应的是江南传统建筑形制，如江南水乡常见的白墙黑瓦建筑。
