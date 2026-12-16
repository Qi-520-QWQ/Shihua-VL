# 失败案例 stageb_met_44632_mingwu（mingwu）——InternVL2.5-2B

- 作品：met_44632（One Hundred Horses，Giuseppe Castiglione (Lang Shining 郎世寧, Italian, Milan 1688–1766 Beijing). One Hundred Horses, datable to 1723–25. Handscroll; ink on paper. Object Number 1991.）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下半部可辨认出什么动物，分别位于何处？请结合体貌、姿态及有无骑乘用具的细节，说明其形象可联系何种传统绘画题材。

## 参考答案（锁定 v0）

画面下半部可辨出三匹马：左下两匹前后交叠，低首近草，其中较靠前的一匹以臀部朝向观者；右下的一匹侧身朝右站立。它们体躯饱满，可见鬃毛、长尾与蹄足，未见马鞍、辔具等骑乘用具。这样的形象可联系传统的骏马、群马题材；本件为《百骏图》的白描稿，并非设色成品。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面下半部可以辨认出两匹马。左侧的一匹马低头吃草，右侧的一匹马站立，面向右侧。这两匹马分别位于画面的中间和右侧。

这两匹马的形象可联系为“牧马图”或“田园牧歌题材”。这些马在田野中吃草，背景是自然景观，体现了田园生活的宁静与自然和谐。
