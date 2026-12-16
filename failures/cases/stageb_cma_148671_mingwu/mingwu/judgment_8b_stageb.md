# 失败案例 stageb_cma_148671_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_148671（Zhongli Quan Crossing the Ocean，Zhongli Quan Crossing the Ocean (鍾離權過海圖), 1368–1644. Zhao Qi (Chinese, active early 1500s). Hanging scroll; ink and colo）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物托举的小物是什么，位于画面的什么位置？请根据其外形与持用方式，说明它可能指向的器物形制或人物图像传统。

## 参考答案（锁定 v0）

人物托举的小物外形似葫芦，位于画面中部偏右、人物抬起的掌心上。它上下鼓腹、中间束腰，顶端有短小突起，结合掌心向上承托的方式，可谨慎理解为葫芦形小瓶一类器物。馆方说明人物是八仙之一的钟离权，提供了道教仙人的图像背景，但未说明此物的具体用途，不能据此确定它是盛酒、盛药的器具或某种专属法器。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的托举小物位于人物的右手，形状像是一个小瓶子或罐子。根据其外形和持用方式，它可能指向的器物形制或人物图像传统可能是道教中的丹药或仙丹。这种形象常见于道教绘画中，象征着长生不老或炼丹术。
