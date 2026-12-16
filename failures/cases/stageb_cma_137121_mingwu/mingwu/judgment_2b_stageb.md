# 失败案例 stageb_cma_137121_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_137121（Lady Xuanwen Giving Instruction on the Rites of Zhou，Lady Xuanwen Giving Instruction on the Rites of Zhou (宣文君授經圖), 1638. Chen Hongshou (Chinese, 1598/99–1652). Hanging scroll; ink and color on silk; image: 172.8 ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中部人物前方，带彩色边饰的长方形陈设是什么？请指出其位置和结构细节，并说明它可能属于何种家具形制或器用传统。

## 参考答案（锁定 v0）

画面中部、中央端坐女子前方有一张长方形矮案：案面长而低，覆有蓝底彩边案衣（蓝地饰红、金纹样），案上置红匣、插花瓶与绿色圆柱形器物。此案当为讲授场合所用的长案类家具，但仅凭本图与馆方描述无法确认其为罗汉床，亦无法确认硬木榫卯与螺钿工艺；馆方描述未命名此陈设。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面中部人物前方的长方形陈设带有彩色边饰，可能是“长卷画”或“条幅”，用于装饰长卷画。这种陈设通常用于展示重要文事或仪式，位置位于画幅中央，以突出其重要性。它可能属于供桌或供案，这在传统中国绘画中用于放置祭品或供品。
