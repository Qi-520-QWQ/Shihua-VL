# 失败案例 stageb_cma_143776_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_143776（Clouds and Waves at the Wu Gorge，Clouds and Waves at the Wu Gorge (巫峽雲濤圖), c. 1547–67. Xie Shichen (Chinese, 1487–after 1567). Hanging scroll; ink and light color on paper; painting: 243.1 x 90）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中的水上交通工具是什么，位于画面何处？请结合可辨认的构件与轮廓，说明它指向何种传统形制。

## 参考答案（锁定 v0）

画中的水上交通工具是一艘有桅的船，位于画面下部中央略偏左的峡江波涛中。可辨认出狭长的船体、翘起的船端和竖立的桅杆，这些构件与轮廓指向传统帆船的形制。仅凭画面不能确认更具体的地方船型。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中的水上交通工具是船，位于画面下方偏中间的位置。船上有一人。根据船的形状、帆的样式和桨的配置，它指向传统的木船形制。
