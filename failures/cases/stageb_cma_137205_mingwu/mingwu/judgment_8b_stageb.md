# 失败案例 stageb_cma_137205_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137205（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中带顶盖和成排立柱的长条状建筑是什么？请指出其位置，并依据屋顶、支撑及连接方式，说明它可能对应哪种传统建筑形制。

## 参考答案（锁定 v0）

这是一段有顶、列柱支撑的长廊，位于画面下部的山石旁，从中下方折转伸向右下方。屋顶沿狭长廊道连续展开，檐下柱间较为开敞，各廊段在转折处相接，因此形制上可能对应传统的曲廊或廊桥式建筑。仅凭此图不能确认它是否跨水连接两岸，不宜将“廊桥”作为确定名称。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的长条状建筑位于画面中部偏右的位置。它有顶盖和成排立柱，屋顶为曲线形，支撑结构为柱状，连接方式为连续的梁架。这种建筑形制可能对应于中国传统建筑中的“廊”或“长廊”，通常用于连接建筑群或作为园林中的步道。
