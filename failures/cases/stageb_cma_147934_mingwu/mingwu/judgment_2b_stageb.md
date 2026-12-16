# 失败案例 stageb_cma_147934_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_147934（Buddha Amitābha with Two Attending Bodhisattvas，Buddha Amitābha with Two Attending Bodhisattvas, 1200s. China, Southern Song dynasty (1127–1279). Hanging scroll; ink and color on silk; painting: 134 x 79.7 cm）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下部的粉红色花瓣状承托物是什么？请指出其具体位置，并说明这种形制与哪类造像传统有关。

## 参考答案（锁定 v0）

画面下部的粉红色花瓣状承托物是莲花座（莲台），位于中央阿弥陀佛及左右两位胁侍立像的足下。这种以莲瓣承托人物的形制与佛教造像中的莲台传统有关，本图所绘为阿弥陀佛、观音和大势至三尊。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面下部有粉红色花瓣状的承托物，位于两位站立人物的脚下。这种形制与唐代洛阳白菜像的形制有关，用于托举和装饰佛像或圣像。
