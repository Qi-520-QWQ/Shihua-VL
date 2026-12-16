# 失败案例 stageb_cma_136668_mingwu（mingwu）——MiniCPM-V-2_6-int4

- 作品：cma_136668（The Lantern Night Excursion of Zhong Kui，The Lantern Night Excursion of Zhong Kui (鍾馗元夜出遊圖), late 1200s–early 1300s. Yan Hui (Chinese, active 1270–1310). Handscr）
- 考生模型：MiniCPM-V-2_6-int4（T4 GPU，int4，max_num=9；详见 prediction_minicpm_v26_int4_stageb.json）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请从画面人物所携的物件中选出一件可辨认的器物，说明它是什么、位于画面何处，并结合外形细节判断它指向何种传统或器物形制。

## 参考答案（锁定 v0）

可辨认的一件器物是外覆牛皮的折椅，由队列中的一人携带。按自右向左的次序，携椅者位于持械者之后、携琴书笔砚者之前。椅体收折、外覆牛皮的形态，支持将它辨为可以随行携带的折叠坐具，不足以进一步断定某一特定时代或产地的椅式。

## MiniCPM 回答（全文见 prediction_minicpm_v26_int4_stageb.json）

画面中可辨认的器物是一把长矛。它位于画面的中间部分，由一个持矛的人物手持。长矛是一种传统的武器，通常用于古代战争和狩猎。它的长杆和尖头设计表明它可能用于刺击敌人或猎物。这种武器的描绘反映了中国古代军事和狩猎文化，可能指向了特定的历史时期或军事传统。
