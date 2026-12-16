# 失败案例 stageb_cma_149076_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149076（Water Buffalo and Herdboys，Water Buffalo and Herdboys (牧牛圖), late 1200s–early 1300s. China, Yuan dynasty (1271-1368). Hanging scroll; ink on silk; painting: 23.7 x 50.5 cm (9 5/16 x 19 7/）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测确定断言“画中没有人物”，与馆方描述童子给水牛饮水（参考答案 required_facts 明列）直接矛盾；并臆造“牛在田间劳作或休息”的象征解读，参考答案只言饮水/洗浴与农家牧牛生活。漏掉两头水牛数量与左侧洗浴只扣 strict。

## 题干

画中有角的动物是什么，相伴人物可能扮演何种角色，它们分别位于何处？请结合动物外形与人物动作，说明这一组合指向何种传统生活场景或题材。

## 参考答案（锁定 v0）

有角的动物是两头体躯粗壮、牛角弯曲的水牛。左侧中下部的一头在池水中洗浴，右下岸边的一头俯首饮水。馆方所述给牛饮水的童子可能是牧童，其活动位置对应右下岸边的饮牛处，但所给原图中人物不易辨认，不宜补定具体手势。牛与照料者的组合指向农家儿童照看耕牛、池畔牧牛饮水的生活题材，也可据馆方说明读作禅宗开悟过程的隐喻，而非唯一确定的解释。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的动物是牛，画中没有人物。牛位于画面的右侧，靠近水边。牛的外形和姿态表明它可能是在饮水或休息。

由于画中没有人物，因此无法确定任何人物角色。

这一组合指向了传统的农耕生活场景，牛是农业生产中的重要动物，通常与耕作和劳作相关。牛在田间劳作或休息的场景在中国传统绘画中常见，象征着勤劳和丰收。
