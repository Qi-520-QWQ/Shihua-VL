# 失败案例 stageb_cma_151540_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_151540（Listening to the Qin (Zither)，Listening to the Qin (Zither) (聽琴圖), 1150–after 1225. Liu Songnian (Chinese, c. 1150-after 1225). Album leaf; ink and slight color on silk; image: 23.8 x 24.6 c）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中与坐者手部动作相关的长条形器物是什么，位于画面何处？请结合可见形制与人物姿态，说明它指向何种传统活动。

## 参考答案（锁定 v0）

这件长条形器物是古琴（七弦琴），位于画面左侧松下，横放在左侧坐者身前的桌案上。琴体扁长，坐者的手伸向琴面，呈抚弦弹奏之态。结合右侧人物相对静坐的姿态，画面表现的是传统的抚琴与听琴活动。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中与坐者手部动作相关的长条形器物是“拍子”，位于画面左侧的中轴线上。根据人物姿态，坐着的人似乎在打拍子，可能指向传统音乐活动。
