# 失败案例 stageb_cma_143462_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_143462（Ink Flowers，Ink Flowers (墨花圖), 1361. Zhao Zhong (Chinese, second half of the 1300s). Handscroll; ink on paper; overall: 31.8 x 153.2）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中花瓣外卷、花蕊细长的花卉可能是什么？请指出其位置与辨认依据，并说明枝叶的呈现方式与何种传统花卉画形制相近。

## 参考答案（锁定 v0）

画面右半部花枝上的花卉可能是百合，其花瓣向外反卷、花蕊细长并外伸，可作为辨认依据。枝叶以细线勾勒轮廓和叶脉，辅以轻淡墨色晕染塑形。这样的表现呼应院体传统的工细设色花卉，但本卷只用水墨，呈白描墨花风格。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的花卉可能是兰花。辨认依据是花瓣外卷、花蕊细长，这是兰花的典型特征。兰花通常位于画面的右侧，其位置和形态与传统兰花画形制相近。枝叶的呈现方式也符合传统兰花画的风格，线条流畅，自然舒展。
