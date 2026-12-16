# 失败案例 stageb_cma_145010_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_145010（Shakyamuni Emerging from the Mountains，Shakyamuni Emerging from the Mountains (出山釋迦圖), 1244. China, Southern Song dynasty (1127–1279). Hanging scroll; ink on paper; painting: 70.7 x 30.3 cm (27 13/16）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物所披的衣物是什么，位于画面何处？请结合衣缘、衣褶及披裹方式，说明其可能指向哪类传统服饰或造像形制。

## 参考答案（锁定 v0）

从画面看，人物所披为宽大的长袍式披衣，位于画面中部偏下，衣料自肩侧向胸前裹合。衣缘以较深的线条突出，胸前可见翻折搭叠，长褶向下延伸，衣摆向画面右侧展开。结合馆方关于释迦出山的说明，这种披裹可理解为袈裟式佛衣，与单人立像的形态相合，但不能据此确定具体袈裟制式。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中人物所披的衣物是长袍，位于画面中部偏左。衣褶从肩部向下渐细，符合传统中国画衣褶表现方式，指向古代服饰，可能是古代官员或士人的装束。
