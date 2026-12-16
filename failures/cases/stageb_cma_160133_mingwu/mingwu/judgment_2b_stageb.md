# 失败案例 stageb_cma_160133_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_160133（Quails and Sparrows in an Autumn Scene，Quails and Sparrows in an Autumn Scene (秋景鶉雀圖), 1347. Wang Yuan (Chinese, c. 1299–after 1366). Hanging scroll, ink on pa）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中轮廓曲折、带有孔洞的物象是什么，位于何处？请依据其外形，说明它可联系何种传统或形制。

## 参考答案（锁定 v0）

这是湖石，位于画面中下部偏右、竹丛前方。它曲折而带孔洞的外形，可联系湖石式的形制；这一联系限于外形，不能据此确认具体产地或某一特定传统。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面中轮廓曲折、带有孔洞的物象是石笋或石芽，位于画面中部偏右。它可联系山水画或园林画中的传统形制，类似于宋、元以来流行的石景画题材。
