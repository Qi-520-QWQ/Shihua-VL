# 失败案例 stageb_cma_137208_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_137208（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中可辨认的小型建筑是什么，位于画面何处？请结合屋顶、支撑和开口等可见细节，说明其指向的传统建筑形制。

## 参考答案（锁定 v0）

画面下部中央、松树群右侧的小建筑可辨为一座山亭。它的屋顶中部高起、檐缘向外伸展，顶下可见柱状支撑，侧面留有较大的开口；这些可见细节指向有顶、以柱承托的传统亭式建筑。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中可辨认的小型建筑是亭子，位于画面的右下方。其屋顶为典型的歇山顶式样，四角上翘，并覆盖着灰色瓦片。亭子的支撑结构为木制，开口为拱形，这是中国传统建筑中常见的形制。
