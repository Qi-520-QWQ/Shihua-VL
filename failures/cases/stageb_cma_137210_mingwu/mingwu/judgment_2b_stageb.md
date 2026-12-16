# 失败案例 stageb_cma_137210_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_137210（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：rater_a正确：“位于中部偏右、靠近山体之间”与参考答案“右上部远处水面”相悖，属具体位置误断；遗漏低矮弯曲船身与桅杆帆形只扣strict。

## 题干

水面上带竖向构件的细小物象是什么，位于画面何处？请结合其底部轮廓与上部结构，指出它对应的传统器物形制。

## 参考答案（锁定 v0）

这一细小物象可辨为带桅帆的舟船，位于画面右上部、远山前的水面上。其底部呈低矮、略弯的舟形轮廓，上部可见竖立的桅杆及帆形线条，对应传统桅帆船的形制。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

这幅画中，水面上带竖向构件的细小物象是船。它位于画面的中部偏右，靠近山体之间。船的形制对应的是传统的水上交通工具，如古代的舟船。
