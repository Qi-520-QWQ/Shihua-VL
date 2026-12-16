# 失败案例 stageb_cma_149390_bimo（bimo）——InternVL2.5-2B

- 作品：cma_149390（White-Robed Guanyin，White-Robed Guanyin (白衣觀音菩薩像), late 1200s–early 1300s. Jueji Yongzhong (Chinese, active around 1300), inscribed by Zhong）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣褶与面部的线条在粗细、转折及墨色上有何特点，题字与人物之间的留白又怎样影响构图？无法辨明的部分可答“无法判断”。

## 参考答案（锁定 v0）

人物以少量墨线迅速勾写，衣褶线条偏细，粗细变化不大，转折多为舒展的弧线，局部衣角有较尖的折转。面部五官的线条比衣褶更细、更浅淡，细小转折的具体形态无法判断。题字居上、人物居下，其间的留白在视觉上拉开两者的距离，可使构图显得疏朗，并形成上下呼应。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

这幅画的人物衣褶线条细长、流畅，面部线条简洁，以细线勾勒出五官，表现出人物的宁静。

题字使用的是比较粗犷的线条，与人物线条形成对比，题字部分墨色浓淡变化丰富，增强了视觉层次感。留白部分在人物头部和肩部，使得画面更加透气，增强了整体的宁静氛围。

无法判断。
