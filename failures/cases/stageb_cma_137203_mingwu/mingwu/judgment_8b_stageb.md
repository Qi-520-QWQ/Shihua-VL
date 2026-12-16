# 失败案例 stageb_cma_137203_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137203（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中内部可见人影的建筑是什么，位于何处？请结合屋顶轮廓、开口与围合方式，判断它可能对应哪种传统建筑形制。

## 参考答案（锁定 v0）

可见人影的是画面左下方、崖脚枯树旁临水的一座低矮亭屋。屋顶轮廓横长而有斜坡，檐下柱框之间留有较大的开口，局部围板使屋身呈半围合状态。结合这些可见特征，它可能对应茅亭或临水小榭一类的半敞开建筑，不宜进一步确定具体的屋顶类型。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的建筑位于画面中央偏左的位置。从屋顶的轮廓、开口的形状和围合方式来看，它可能对应一种传统的中式建筑形制，如亭子或楼阁。屋顶是典型的歇山顶或悬山顶，有明显的飞檐和翘角，建筑四周有围栏或栏杆，符合亭子或楼阁的特征。
