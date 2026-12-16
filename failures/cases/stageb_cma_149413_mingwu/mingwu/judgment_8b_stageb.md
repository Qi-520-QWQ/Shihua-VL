# 失败案例 stageb_cma_149413_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149413（River Village:  Fisherman's Joy，River Village:  Fisherman's Joy (江村漁樂圖), c. 1302–3. Zhao Mengfu (Chinese, 1254–1322). Fan painting mounted as album leaf）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中承载人物的细长物体是什么，分别位于何处，其外形与人物动作可联系到哪类传统水上活动或器物形制？

## 参考答案（锁定 v0）

画中承载人物的是两条细长的小渔舟，均在画面左下方水面：一条更靠左、位置略高，另一条在它的右下方。舟身狭窄、舟端上翘，人物似在持桨操舟，可联系到传统渔人划舟一类水上活动。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的细长物体是船桨，分别位于画面的左下角和右下角。这些船桨与人物动作联系到传统的水上活动，如划船或钓鱼。其外形与古代的船桨相似，可能用于捕鱼或运输。
