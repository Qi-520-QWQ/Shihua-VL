# 失败案例 stageb_met_36095_mingwu（mingwu）——InternVL2.5-8B

- 作品：met_36095（Landscape of the four seasons，Wei Zhike）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请辨认画面中树丛掩映的一处建筑：它是什么、位于画面何处，其屋顶与开间等可见细节指向哪类传统建筑形制？

## 参考答案（锁定 v0）

树丛掩映的是一座茅屋式的小屋，位于画面中下部偏右。它为单层，屋顶呈坡面，正面可见分隔的开间，中部较为敞开，整体近于传统山居草堂的形制。馆方说明卷中地点尚未得到确证，不能据此把这座小屋落实为某处具名建筑。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的建筑位于画面右下角，被树丛掩映。从屋顶形状和结构来看，它可能是一座亭子或小庙。屋顶为歇山顶，开间较小，符合传统园林中供人休憩或观赏的亭子建筑形制。
