# 失败案例 stageb_cma_149125_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149125（Leaping Carp，Leaping Carp (藻魚圖), 1368–1644. Liu Jie (Chinese, c. 1447–1520s). Hanging scroll, ink and color on silk; image: 140.5 x 8）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中体量最大的动物是什么，位于何处，有哪些可据以辨认的形态细节？请结合周围物象，说明这一组合可联系何种传统绘画题材或形制。

## 参考答案（锁定 v0）

画中体量最大的是一条鲤鱼，位于画面中上部并延向右侧，头朝左，身体向右下弯曲。它有圆眼、张开的口、重叠的鳞纹，以及展开的鱼鳍和宽大的尾鳍。大鲤与周围小鱼、水草及几何状叶丛的组合，可联系花鸟画中的鱼藻（藻鱼）题材，其中叶丛据馆方判断可能是菱角。结合大鲤的弯身姿态与群鱼，可联想到“鲤跃龙门”、寓意科举登第的解读；馆方也提出另一说，认为大鲤并非跃起，而是在引导幼鱼拜天。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中体量最大的动物是鱼，位于画面中央偏左的位置。鱼的形态细节包括：

1. 鱼体呈流线型，鳞片清晰可见。
2. 鱼鳍展开，尾鳍呈扇形。
3. 鱼的眼睛较大，有光泽。

周围物象包括：

1. 左上角有几片叶子。
2. 右上角有一堆石块。
3. 画面下方有几条较小的鱼和植物。

这种组合可能联系到“鱼藻图”这一传统绘画题材，通常表现鱼在水中游动，周围有水草、石块等元素，象征吉祥和丰收。
