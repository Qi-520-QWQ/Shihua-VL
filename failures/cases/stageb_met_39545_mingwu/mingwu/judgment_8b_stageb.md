# 失败案例 stageb_met_39545_mingwu（mingwu）——InternVL2.5-8B

- 作品：met_39545（Liu Chen and Ruan Zhao Entering the Tiantai Mountains，Zhao Cangyun）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物所携、表面有密集竖线的器物是什么？请说明它在画面中的位置，并依据外形与携带方式判断其所属形制或相关传统活动。

## 参考答案（锁定 v0）

赵苍云（宋宗室赵氏）所绘画面中，所问器物位于右侧人物的背后，是一件篓筐状的背负容器。它呈纵长筒状，表面有密集竖向条线，依外形与肩背携带方式，可判断为背篓一类。现有摘录未说明其具体用途，不能确定它是采药专用的药篓。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的器物是古琴。它位于画面右侧人物的手中。古琴是一种传统的弦乐器，通常由琴身和琴弦组成，常用于弹奏和演奏。人物以抱持的方式携带，符合古琴的形制和传统携带方式。
