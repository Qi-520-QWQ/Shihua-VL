# 失败案例 stageb_cma_149414_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149414（Garden for Solitary Enjoyment，Garden for Solitary Enjoyment (獨樂園), 1515–52. Qiu Ying (Chinese, 1494–1552). Handscroll; ink and light color on silk; pa）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请选出画面中一处可辨认的建筑，说明它是什么、位于何处，并根据屋顶、支撑或围合等可见细节，指出其可能对应的建筑形制或造园传统。

## 参考答案（锁定 v0）

画心左端有一座敞口亭：坡顶、檐下带青绿檐带，木柱支撑，四周围有低栏，亭内有一名白衣人物端坐；亭旁为篱笆围合的整齐种植畦地。此亭当为独乐园七处建筑之一（馆方描述称园有七处建筑、各指一位历史人物），但仅凭本图与馆方描述无法确认其为七处中的哪一处、所指历史人物为何；屋顶具体制式亦无法确认。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的建筑位于画面右侧，是一个亭子。亭子通常位于园林中，供人休憩。其屋顶为歇山顶，支撑结构为木柱，周围有栏杆围合。这种建筑形制常见于中国古代园林，体现了造园传统中对自然环境的融合和人文景观的营造。
