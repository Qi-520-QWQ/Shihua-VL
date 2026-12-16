# 失败案例 stageb_cma_143776_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_143776（Clouds and Waves at the Wu Gorge，Clouds and Waves at the Wu Gorge (巫峽雲濤圖), c. 1547–67. Xie Shichen (Chinese, 1487–after 1567). Hanging scroll; ink and light color on paper; painting: 243.1 x 90）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中的水上交通工具是什么，位于画面何处？请结合可辨认的构件与轮廓，说明它指向何种传统形制。

## 参考答案（锁定 v0）

画中的水上交通工具是一艘有桅的船，位于画面下部中央略偏左的峡江波涛中。可辨认出狭长的船体、翘起的船端和竖立的桅杆，这些构件与轮廓指向传统帆船的形制。仅凭画面不能确认更具体的地方船型。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画中的水上交通工具是船，位于画面的下方偏右位置。船的轮廓和桅杆清晰可见，指向传统的中式帆船形制。
