# 失败案例 stageb_cma_173756_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_173756（Eagles，Eagles (雙鷹圖), 1368–1644. China, Ming dynasty (1368–1644). Ink and color on silk panel; painting: 167.2 x 98.4 cm (65 13/）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中的两只禽鸟是什么、各位于何处？请依据喙、爪与羽纹等可见细节进行辨认，并指出其形象可联系哪类传统禽鸟图像或题材。

## 参考答案（锁定 v0）

画中两只禽鸟均为鹰：一只位于画面左上部，另一只在其右下方、画面中部偏左处，均栖于岩石高处。两鸟喙端钩曲，足爪抓握栖处，翼羽层叠排列且羽缘较浅，这些可见细节与馆方所称的鹰相互印证。其形象可联系传统花鸟画中的鹰图、双鹰题材；两鹰高处安栖的姿态，或可理解为贤明帝后的理想化形象，这是馆方提出的一种可能寓意。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的两只禽鸟是松鸡。左边的松鸡位于画面左上方，靠近岩石和花丛。右边的松鸡位于画面中央偏右，靠近树枝和花朵。

松鸡的形象可以联系到传统的山水画题材，尤其是与自然景观结合的鸟类描绘。松鸡的特征包括其独特的喙形、爪子和羽毛纹理，这些细节在画面中都有所体现。
