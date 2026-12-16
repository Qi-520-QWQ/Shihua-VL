# 失败案例 stageb_cma_137211_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_137211（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

水面上以细线勾出的微小物象是什么，位于画面何处？请依据其轮廓与构件，说明它指向何种传统形制。

## 参考答案（锁定 v0）

水面上以细线勾出的微小物象是两艘小舟，位于画面上方偏右、远岸线下的海面。舟身轮廓低平，上方可见竖杆与帆面状轮廓，可理解为桅杆和帆，因而似属传统帆舟形制。仅凭这些简笔，不能确定更具体的船型。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

水面上细线勾出的是几只飞鸟，位于画面中下方靠近悬崖之处。其轮廓与构件指向传统水墨画中的写意风格。
