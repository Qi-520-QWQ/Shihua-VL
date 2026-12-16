# 失败案例 stageb_cma_137204_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137204（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测将建筑定性为“乡村小屋/民居”，与参考“水阁或水榭一类”不符，属具体形制误判；并列举“歇山顶”为可能制式，触及参考禁断言（屋顶细部简略、不能确证具体制式）；遗漏水岸、松树、檐口外伸、正面大开口、格状窗线只扣 strict。

## 题干

请辨认画面中的建筑物象，说明它是什么、位于何处，并依据屋顶、开口等可见细节，判断它可能对应的传统建筑形制。

## 参考答案（锁定 v0）

画面下部偏左、松树旁的水岸边，有一座小型临水建筑，可辨作水阁或水榭一类。屋顶画成单层坡顶，檐口外伸，正面开口较大，一侧可见格状窗样的线条。整体可能属于半开敞的临水亭榭，但屋顶细部简略，不能确证具体的屋顶制式。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的建筑物位于画面的左下角，是一个小型的房屋。从屋顶的形状和建筑风格来看，它可能是一个传统的中国乡村小屋。屋顶是典型的歇山顶或单檐坡顶，屋檐下没有明显的斗拱结构，这表明它可能是一个较为简单的民居建筑。

不确定性说明：由于图像的分辨率和细节有限，无法完全确定建筑的具体形制和位置。
