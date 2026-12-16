# 失败案例 stageb_cma_137217_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137217（Samantabhadra，Samantabhadra (普賢菩薩), 1100s. China, Southern Song dynasty (1127-1279). Hanging scroll; ink and color on silk; image: 114.8 x 55.1 cm (45 3/16 x 21 11/16 in.); m）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请辨认画中承托主像的动物，说明它是什么、位于画面何处，并指出可辨认的形貌或装饰细节。它可能指向何种宗教图像传统或坐骑形制？

## 参考答案（锁定 v0）

承托主像的是一头浅色象，位于画面下部、主像的莲座下方，头朝画面左侧。它的长鼻向下垂，末端弯曲，身上覆有红绿相间的装饰织物。结合馆方所述《法华经》中普贤菩萨乘六牙象的记载，这一坐骑可联系到普贤乘象的佛教图像传统，但不宜据此断言画上六根象牙均清晰可数。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的主像承托动物是一只狮子。狮子位于画面的下方，位于主像的脚下。它身上装饰有华丽的鞍具和装饰物，显示出一种庄严和神圣的氛围。

狮子在许多宗教图像中象征着力量和威严，尤其是在佛教和印度教中，狮子常被视为佛陀或神灵的坐骑。这种形象可能指向佛教中的狮子坐骑，象征着佛陀的威严和智慧。
