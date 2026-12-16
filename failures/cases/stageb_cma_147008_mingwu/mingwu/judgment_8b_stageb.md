# 失败案例 stageb_cma_147008_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_147008（Bodhidharma Meditating Facing a Cliff，Bodhidharma Meditating Facing a Cliff, late 1200s. China, Song dynasty (960-1279). Hanging scroll; ink on silk; painting）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中主要人物的衣饰是什么，有哪些可辨认的形制细节？请指出人物所在的位置，并说明这些细节可能指向何种传统。

## 参考答案（锁定 v0）

画面下部偏右、崖前的坐者是达摩，身披宽大的袍衣；头部外缘似有连到肩背的覆布，膝前可见层叠铺展的衣褶。慧可位于画面左下方、达摩身后，也着袍服。结合馆方称达摩为中国禅宗传说中的创始者，这类袍式披衣可能指向佛教禅僧的衣着传统，但不宜进一步断定某一具体僧衣制式。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的主要人物穿着传统的僧袍，衣饰宽松，袖子宽大，衣领和袖口有细致的装饰。人物坐在一块石头上，旁边有另一个小人物，可能是在进行某种宗教或修行活动。

位置上，主要人物位于画面的中央偏下位置，周围有山石和树木，环境显得宁静而自然。

这些细节可能指向禅宗或佛教的传统，僧袍和打坐的姿势是典型的禅修或佛教修行场景。
