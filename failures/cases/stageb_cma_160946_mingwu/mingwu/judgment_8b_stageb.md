# 失败案例 stageb_cma_160946_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_160946（Herdboys and Buffalo in Landscapes，Herdboys and Buffalo in Landscapes (牧牛圖), 1200s. Guo Min (Chinese, mid-late 1200s). Pair of hanging scrolls; ink on silk; painting: 92.7 x 56.5 cm (36 1/2 x 22 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测将题材定为“传统农耕…用于农业劳动”，与参考答案“牧童牧牛、乡村放牧生活题材”直接相悖，且触禁断言“画面表现水牛拉犁耕田的场景”。未区分左右幅位置与动作（抵角相斗/结伴涉水）只扣 strict。

## 题干

两幅画中成组出现的动物是什么，分别位于哪里？请结合角形、体态或动作等可见细节辨认，并说明它们指向哪类传统生活题材。

## 参考答案（锁定 v0）

两幅中成组出现的动物都是水牛，弯曲的牛角和硕大厚重的体躯可作为辨认依据。左幅的水牛位于画面下部近景，低头抵角相斗；右幅的水牛位于画面下部的溪流中，结伴涉水。结合牧童和曲溪田园环境，可归入传统的牧童牧牛、乡村放牧生活题材。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

两幅画中成组出现的动物是牛。它们位于画面的下方，可以看到牛角和牛的身体轮廓。这些牛指向传统农耕题材，因为牛在中国古代常被用于农业劳动，象征着勤劳和丰收。
