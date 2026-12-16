# 失败案例 stageb_cma_147008_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_147008（Bodhidharma Meditating Facing a Cliff，Bodhidharma Meditating Facing a Cliff, late 1200s. China, Song dynasty (960-1279). Hanging scroll; ink on silk; painting）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中主要人物的衣饰是什么，有哪些可辨认的形制细节？请指出人物所在的位置，并说明这些细节可能指向何种传统。

## 参考答案（锁定 v0）

画面下部偏右、崖前的坐者是达摩，身披宽大的袍衣；头部外缘似有连到肩背的覆布，膝前可见层叠铺展的衣褶。慧可位于画面左下方、达摩身后，也着袍服。结合馆方称达摩为中国禅宗传说中的创始者，这类袍式披衣可能指向佛教禅僧的衣着传统，但不宜进一步断定某一具体僧衣制式。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中主要人物穿着长袍，位于画面下方偏右。衣饰细节包括宽大的袍子，衣摆自然垂下，衣袖宽大，袖口宽大。这些细节指向传统中国画中的士人形象，通常穿着长袍，表现出一种闲适、高洁的气质。
