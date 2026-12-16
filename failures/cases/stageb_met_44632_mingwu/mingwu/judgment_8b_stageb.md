# 失败案例 stageb_met_44632_mingwu（mingwu）——InternVL2.5-8B

- 作品：met_44632（One Hundred Horses，Giuseppe Castiglione (Lang Shining 郎世寧, Italian, Milan 1688–1766 Beijing). One Hundred Horses, datable to 1723–25. Handscroll; ink on paper. Object Number 1991.）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下半部可辨认出什么动物，分别位于何处？请结合体貌、姿态及有无骑乘用具的细节，说明其形象可联系何种传统绘画题材。

## 参考答案（锁定 v0）

画面下半部可辨出三匹马：左下两匹前后交叠，低首近草，其中较靠前的一匹以臀部朝向观者；右下的一匹侧身朝右站立。它们体躯饱满，可见鬃毛、长尾与蹄足，未见马鞍、辔具等骑乘用具。这样的形象可联系传统的骏马、群马题材；本件为《百骏图》的白描稿，并非设色成品。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画面下半部可辨认出三匹马。它们分别位于画面的左侧、中间和右侧。

1. **左侧马**：低头在吃草，姿态自然，没有骑乘用具。
2. **中间马**：站立，身体稍微弯曲，似乎在吃草，也没有骑乘用具。
3. **右侧马**：站立，头部微微抬起，同样没有骑乘用具。

这些马匹的形象和姿态可以联系到中国传统绘画中的“牧马图”题材。这种题材通常描绘马匹在自然环境中的活动，如吃草、休息等，常用于表现人与自然和谐相处的主题。
