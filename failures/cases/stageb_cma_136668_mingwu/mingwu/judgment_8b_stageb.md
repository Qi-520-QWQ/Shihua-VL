# 失败案例 stageb_cma_136668_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_136668（The Lantern Night Excursion of Zhong Kui，The Lantern Night Excursion of Zhong Kui (鍾馗元夜出遊圖), late 1200s–early 1300s. Yan Hui (Chinese, active 1270–1310). Handscr）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请从画面人物所携的物件中选出一件可辨认的器物，说明它是什么、位于画面何处，并结合外形细节判断它指向何种传统或器物形制。

## 参考答案（锁定 v0）

可辨认的一件器物是外覆牛皮的折椅，由队列中的一人携带。按自右向左的次序，携椅者位于持械者之后、携琴书笔砚者之前。椅体收折、外覆牛皮的形态，支持将它辨为可以随行携带的折叠坐具，不足以进一步断定某一特定时代或产地的椅式。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的可辨认器物是位于画面右侧的一位人物所持的圆形物件。它看起来像是一个茶杯，位于人物的手中。结合外形细节，这个茶杯可能指向中国古代的茶文化，具体来说，它可能是一种传统的茶具，如唐代的“越窑”茶杯。这种茶杯通常用于品茶，反映了古代文人雅士的生活情趣。
