# 失败案例 stageb_cma_137217_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_137217（Samantabhadra，Samantabhadra (普賢菩薩), 1100s. China, Southern Song dynasty (1127-1279). Hanging scroll; ink and color on silk; image: 114.8 x 55.1 cm (45 3/16 x 21 11/16 in.); m）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：rater_a正确：预测编造“头饰”作为装饰细节，参考的装饰只是象身覆有的红绿相间装饰织物，未提头饰；且未说明鼻部下垂弯曲等关键细节。

## 题干

请辨认画中承托主像的动物，说明它是什么、位于画面何处，并指出可辨认的形貌或装饰细节。它可能指向何种宗教图像传统或坐骑形制？

## 参考答案（锁定 v0）

承托主像的是一头浅色象，位于画面下部、主像的莲座下方，头朝画面左侧。它的长鼻向下垂，末端弯曲，身上覆有红绿相间的装饰织物。结合馆方所述《法华经》中普贤菩萨乘六牙象的记载，这一坐骑可联系到普贤乘象的佛教图像传统，但不宜据此断言画上六根象牙均清晰可数。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中承载主像的动物是象，位于画面下方。象的形貌细节包括其独特的鼻子和耳朵，装饰细节包括其装饰华丽的身体和头饰。它可能指向佛教图像传统中的坐骑，因为象在佛教艺术中经常作为神灵的坐骑。
