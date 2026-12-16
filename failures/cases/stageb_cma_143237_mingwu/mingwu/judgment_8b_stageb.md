# 失败案例 stageb_cma_143237_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_143237（Herbaceous Peony，Herbaceous Peony (五色芍藥圖), 1685. Yun Shouping (Chinese, 1633–1690). Hanging scroll; ink and color on silk; painting: 118.7 x 71.8 cm (46 3/4 x 28 1/4 in.); overa）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中的主要花卉是什么，分别位于哪些位置？请结合花叶细节和茎枝的呈现方式说明辨认依据，并判断其指向何种传统花卉画形制。

## 参考答案（锁定 v0）

主要花卉是芍药（草芍药）：左上部为浅粉花，其右下是白花；右侧中部为粉白花，其左下是灰紫花；下部近中央偏左另有一朵淡红花。层叠繁密的花瓣、狭长而有分裂的绿叶，以及纤细弯曲的花茎，共同提供辨认依据。画面未画根部和地面，带花叶的枝段独立展开，形制上可判断为传统的折枝花卉。题款中的“没骨”是在描述北宋佚名画家的旧画，不能直接当作本幅的自述。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的主要花卉是牡丹。画面中牡丹花分别位于左上角和右下角。

辨认依据：
1. **花形**：牡丹的花瓣层叠，形态饱满，颜色丰富，从白色到粉色不等。
2. **叶形**：叶片宽大，边缘有锯齿，叶脉清晰，这是牡丹叶的典型特征。
3. **茎枝**：茎干较粗，分枝明显，与牡丹的茎枝特征相符。

传统花卉画形制：
这幅画采用了工笔重彩的技法，注重细节描绘，色彩鲜艳，线条流畅，符合传统牡丹画的特点。
