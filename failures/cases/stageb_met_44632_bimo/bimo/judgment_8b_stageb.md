# 失败案例 stageb_met_44632_bimo（bimo）——InternVL2.5-8B

- 作品：met_44632（One Hundred Horses，Giuseppe Castiglione (Lang Shining 郎世寧, Italian, Milan 1688–1766 Beijing). One Hundred Horses, datable to 1723–25. Handscroll; ink on paper. Object Number 1991.）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

动物轮廓与周围草石的线条在粗细、转折和疏密上有何差异，墨色层次是否明显？请依据可见细节作答，难以辨认之处可答“无法判断”。

## 参考答案（锁定 v0）

此为白描稿，非设色成品。马身轮廓多用较细的线，转折连贯圆缓，躯体内部用线疏，鬃尾则以细长线密排。草叶线条多尖细斜出，局部交错成束；石坡局部线条比马身轮廓粗重，转折较不规则，并夹有密集短线。就这张局部图看，墨色深浅主要体现在线条轻重与疏密上，未见明显的大面积浓淡渲染。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的动物轮廓与周围草石的线条在粗细、转折和疏密上有明显差异。动物轮廓线条较为粗重，转折处较为明显，而草石线条则较为纤细，转折柔和。墨色层次不明显，整体线条较为单一，缺乏明显的深浅变化。
