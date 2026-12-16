# 失败案例 stageb_cma_146713_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_146713（White-Robed Guanyin，White-Robed Guanyin (白衣觀音), late 1200s. Attributed to Zhang Yuehu (Chinese, active 1200s). Hanging scroll; ink on paper; painting: 104.5 x 42.2 cm (41 1/8 x 16 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中插有枝叶的器物是什么，位于何处，有哪些可辨认的器形细节？请结合它与人物的关系，说明其可能指向的传统用途或造像形制。

## 参考答案（锁定 v0）

画中插有枝叶的器物是一只插竹枝的净水瓶，置于画面右侧、白衣观音身旁的岩石台面上。可辨出较小的瓶口、细颈、鼓起的瓶腹和下部收窄的轮廓。馆方说明瓶内盛净水，称为“生命甘露”；结合它与白衣观音相伴的关系，可理解为观音造像中与净水、甘露有关的净瓶配置。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的枝叶器物是一个花瓶，位于人物的右侧。花瓶呈圆柱形，顶部有开口，瓶身修长，瓶口较宽。花瓶中插有几枝竹叶，竹叶细长，分布均匀。

结合花瓶与人物的关系，这种花瓶可能指向传统用途或造像形制为供养器。在佛教造像中，供养器常用于供奉佛祖，象征着对佛祖的敬意和供养。花瓶中的竹叶可能象征着生命力和清新，进一步增强了供养的意义。
