# 失败案例 stageb_cma_137208_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137208（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中可辨认的小型建筑是什么，位于画面何处？请结合屋顶、支撑和开口等可见细节，说明其指向的传统建筑形制。

## 参考答案（锁定 v0）

画面下部中央、松树群右侧的小建筑可辨为一座山亭。它的屋顶中部高起、檐缘向外伸展，顶下可见柱状支撑，侧面留有较大的开口；这些可见细节指向有顶、以柱承托的传统亭式建筑。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的小型建筑位于画面的右下角。它是一个亭子，具有典型的中国传统建筑特征。

1. **屋顶**：屋顶为四角翘起的歇山顶，这种设计常见于亭子，用于提供遮蔽和观赏风景。
2. **支撑**：亭子由几根柱子支撑，柱子排列整齐，符合亭子的结构特点。
3. **开口**：亭子四周有开放的开口，没有围墙，这与亭子的功能相符，即供人休憩和观景。

这些特征共同指向了亭子这一传统建筑形制。
