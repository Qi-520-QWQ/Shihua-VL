# 失败案例 stageb_cma_160138_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_160138（Streams and Mountains，Streams and Mountains (溪山), 1372. Xu Ben (Chinese, 1335–1380). Hanging scroll; ink on paper; image: 92.2 x 37.6 cm (36 5）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中段偏左、山坡间的一组人工构筑物是什么？请说明它们的具体位置，并据可见结构细节判断其形制或关联的营建传统。

## 参考答案（锁定 v0）

画面中段偏左、山坡间有一组人工构筑物：两三座带坡顶的屋宇成组分布，隐于树丛之间。此组与画面右下方侍者开芦扉迎客的茅舍不是同一处。仅凭本图与馆方描述无法确认这组屋宇的用途与具体形制，亦无法确认为佛教墓塔群或宋代仿木石墓。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画面中段偏左的山坡间有一组人工构筑物，看起来像是古代的亭台楼阁。这些建筑位于山腰，依山而建，与自然环境融为一体。从结构细节来看，这些建筑可能采用了传统的木结构，屋顶可能是歇山顶或悬山顶，常见于中国古代建筑中。这些建筑可能用于观景或作为寺庙的一部分，体现了古代中国建筑与自然景观的和谐共生。
