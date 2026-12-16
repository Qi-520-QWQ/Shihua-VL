# 失败案例 stageb_met_36095_mingwu（mingwu）——InternVL2.5-2B

- 作品：met_36095（Landscape of the four seasons，Wei Zhike）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请辨认画面中树丛掩映的一处建筑：它是什么、位于画面何处，其屋顶与开间等可见细节指向哪类传统建筑形制？

## 参考答案（锁定 v0）

树丛掩映的是一座茅屋式的小屋，位于画面中下部偏右。它为单层，屋顶呈坡面，正面可见分隔的开间，中部较为敞开，整体近于传统山居草堂的形制。馆方说明卷中地点尚未得到确证，不能据此把这座小屋落实为某处具名建筑。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面中树丛掩映的建筑是一个茅草屋，位于画面的右下角。其屋顶为茅草覆盖，开间较小，属于传统江南水乡的典型建筑形制。
