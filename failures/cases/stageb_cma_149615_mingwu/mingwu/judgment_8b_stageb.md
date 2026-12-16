# 失败案例 stageb_cma_149615_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149615（Paintings after Ancient Masters: Chrysanthemum and Rock，Paintings after Ancient Masters: Chrysanthemum and Rock, 1598–1652. Chen Hongshou (Chinese, 1598/99–1652). Album leaf, ink and color on silk; overall: 30.2 x 26）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=2.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测断言叶片“椭圆形，边缘有锯齿状”，与参考“叶片较宽圆，边缘略有起伏”相矛盾，属对叶形的具体错误断言；“下方岩石”为湖石的通用说法，不另计；遗漏向左展开、左下小花只扣 strict。

## 题干

画中细长花瓣层层展开的花卉是什么，主要分布在什么位置？请以花瓣、叶形等细节为依据，并说明它与下方物象的搭配指向哪类传统花卉题材。

## 参考答案（锁定 v0）

画中为菊花，花头主要分布在画面中上部、湖石上方，并向左侧展开，左下石旁另有较小的花朵。其花瓣细长，围绕花心层层向外舒展；叶片较宽圆，边缘略有起伏。下方物象是湖石，菊花与石相配，可归入传统“菊石图”一类的花卉题材。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的细长花瓣层层展开的花卉是菊花。主要分布在画面的上方，靠近中心位置。菊花的花瓣细长且层层展开，叶形为椭圆形，边缘有锯齿状。这些特征与下方岩石的搭配指向了传统花卉题材中的“菊石图”，这种题材常见于中国古典绘画中，象征着坚韧和高洁的品质。
