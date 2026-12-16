# 失败案例 stageb_cma_150932_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_150932（Landscape Ink-Play，Landscape Ink-Play, 1300s. Fang Congyi (Chinese, active c. 1340–80). Hanging scroll; ink and color on paper; image: 46.6 x 43.3 cm (18 3/8 x 17 1/16 in.); mount）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中横向细长、带有竖向构件的物象是什么，位于画面何处？请依据可辨认的结构细节，判断它对应何种传统形制。

## 参考答案（锁定 v0）

这是一条小帆船，位于画面中下部偏右的水面上。其船身横向细长，船上可辨竖立的桅杆和帆，船身中段还有弧形篷盖，可据这些结构判断为带篷的单桅小帆舟。仅凭画面不能进一步确认其具体地域船型。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的横向细长、带有竖向构件的物象是一艘船，位于画面的中间偏下位置。根据其结构细节，这艘船可能对应传统的中式帆船或楼船。
