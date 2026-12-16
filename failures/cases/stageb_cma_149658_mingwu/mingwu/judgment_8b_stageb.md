# 失败案例 stageb_cma_149658_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149658（Nine Dragon Pool，Nine Dragon Pool (九龍潭圖), 1690s. Mei Qing (Chinese, 1623–1697). Hanging scroll; ink and light color on paper; image: 92 x）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中小人物身旁的细长物件是什么？请指出它在全幅中的位置，并结合外形说明它属于何种传统用具形制。

## 参考答案（锁定 v0）

画面左下方岩石上有两名小人物，其中站立的白衣人物手持一根细长直杆，斜向上伸出，杆身细直、顶端尖细，未见环钩或分叉；坐着的人物仰首朝向站立者。此杆当为人物所持的手杖类长物，但仅凭本图与馆方描述无法确认其为竹杖、钓竿或僧杖，馆方描述亦未提及此物。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的小人物身旁有一根细长的物件，位于画面左下角。根据外形，它看起来像是一根钓竿。钓竿通常由一根长杆和线组成，用于钓鱼。在这幅画中，钓竿的细长形态和人物的动作暗示了它可能用于垂钓。
