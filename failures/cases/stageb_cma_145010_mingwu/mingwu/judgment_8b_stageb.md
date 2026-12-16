# 失败案例 stageb_cma_145010_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_145010（Shakyamuni Emerging from the Mountains，Shakyamuni Emerging from the Mountains (出山釋迦圖), 1244. China, Southern Song dynasty (1127–1279). Hanging scroll; ink on paper; painting: 70.7 x 30.3 cm (27 13/16）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测将人物位置断言为“中央偏左”，与参考“中部偏下”相矛盾（同 2B 线 145987_mingwu 位置误判先例）；“可能指向汉服或袈裟”为 hedged 表述且袈裟方向正确，不计；遗漏肩侧裹合、翻折搭叠、衣摆右展、释迦出山、单人立像、不能确认制式只扣 strict。

## 题干

画中人物所披的衣物是什么，位于画面何处？请结合衣缘、衣褶及披裹方式，说明其可能指向哪类传统服饰或造像形制。

## 参考答案（锁定 v0）

从画面看，人物所披为宽大的长袍式披衣，位于画面中部偏下，衣料自肩侧向胸前裹合。衣缘以较深的线条突出，胸前可见翻折搭叠，长褶向下延伸，衣摆向画面右侧展开。结合馆方关于释迦出山的说明，这种披裹可理解为袈裟式佛衣，与单人立像的形态相合，但不能据此确定具体袈裟制式。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的角色披着一件长袍，位于画面的中央偏左位置。衣缘宽大，衣褶自然垂落，披裹方式较为宽松。这种服饰可能指向古代的袍服，如汉服或佛教造像中的袈裟。
