# 失败案例 stageb_cma_149413_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_149413（River Village:  Fisherman's Joy，River Village:  Fisherman's Joy (江村漁樂圖), c. 1302–3. Zhao Mengfu (Chinese, 1254–1322). Fan painting mounted as album leaf）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中承载人物的细长物体是什么，分别位于何处，其外形与人物动作可联系到哪类传统水上活动或器物形制？

## 参考答案（锁定 v0）

画中承载人物的是两条细长的小渔舟，均在画面左下方水面：一条更靠左、位置略高，另一条在它的右下方。舟身狭窄、舟端上翘，人物似在持桨操舟，可联系到传统渔人划舟一类水上活动。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中承载人物的细长物体是船。一艘船位于左下角，另一艘位于右下角，与划桨的人相连。船的形状与划桨动作联系到了划船这种传统水上活动或器物形制。
