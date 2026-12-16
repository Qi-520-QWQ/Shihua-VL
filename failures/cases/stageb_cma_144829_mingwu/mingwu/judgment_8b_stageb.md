# 失败案例 stageb_cma_144829_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_144829（Playing the Qin in a Secluded Valley，Playing the Qin in a Secluded Valley (幽壑鳴琴圖), 1548. Imitator of Wen Zhengming (Chinese, 1470–1559). Hanging scroll; ink and light color on paper; overall: 132 x）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下部树旁人物身前的器物是什么，具体位于何处？请结合可见外形和人物姿态，说明它对应的器物形制或传统活动。

## 参考答案（锁定 v0）

树旁人物身前的器物可辨作琴（古琴），位于画面下部偏左的近景，横放在坐者面前。它呈细长条状，结合人物就坐的姿态，可理解为幽谷中的抚琴活动；馆方也说明，绘画中的中国文人常在山水环境中弹琴。人物和器物画得很小，不能据此确认弦数或具体承托方式。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画面下部树旁人物身前的器物是一个卷轴。具体位于人物左侧，靠近树干的位置。

结合可见外形和人物姿态，这个卷轴可能对应的是传统文人活动中的书画创作或阅读。人物姿态悠闲，似乎在欣赏或创作书画，这与古代文人雅士常在自然环境中进行书画创作或阅读的情景相符。
