# 失败案例 stageb_cma_149390_bimo（bimo）——InternVL2.5-8B

- 作品：cma_149390（White-Robed Guanyin，White-Robed Guanyin (白衣觀音菩薩像), late 1200s–early 1300s. Jueji Yongzhong (Chinese, active around 1300), inscribed by Zhong）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣褶与面部的线条在粗细、转折及墨色上有何特点，题字与人物之间的留白又怎样影响构图？无法辨明的部分可答“无法判断”。

## 参考答案（锁定 v0）

人物以少量墨线迅速勾写，衣褶线条偏细，粗细变化不大，转折多为舒展的弧线，局部衣角有较尖的折转。面部五官的线条比衣褶更细、更浅淡，细小转折的具体形态无法判断。题字居上、人物居下，其间的留白在视觉上拉开两者的距离，可使构图显得疏朗，并形成上下呼应。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画中的衣褶线条较为纤细，转折柔和，墨色均匀，表现出一种轻盈流畅的感觉。面部线条则相对粗重，转折明显，墨色较浓，突显出面部的立体感和神态。

题字与人物之间的留白较大，使得画面显得更加空灵和简洁，增强了视觉上的对比和层次感。这种留白处理不仅突出了人物形象，还为整体构图增添了一种宁静和深远的氛围。
