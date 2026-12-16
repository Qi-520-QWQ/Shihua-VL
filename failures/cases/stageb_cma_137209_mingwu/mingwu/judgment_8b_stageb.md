# 失败案例 stageb_cma_137209_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137209（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测将小竹关联为“竹林”母题，与参考“墨竹”表现形制及“枯木竹石”母题不符，属具体母题误判；遗漏枯木下端、石块上方及枝叶具体形态只扣 strict。

## 题干

画中细长叶片交错成簇的植物是什么，位于画面何处？请依据其枝叶形态，指出它关联的传统绘画母题或表现形制。

## 参考答案（锁定 v0）

画中这簇植物是小竹，位于画面右下部，靠近枯木下端，叶簇在石块上方。其枝条纤细，狭长尖叶交错成簇，以墨色简笔写出，可联系“墨竹”的表现形制。结合旁边的枯木与石块，也可将这一组合视为“枯木竹石”一类母题。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的细长叶片交错成簇的植物是竹子。它位于画面的右侧，靠近下方。竹子的枝叶形态与传统绘画中的“竹林”母题相关，常用于表现清雅、坚韧的品格。
