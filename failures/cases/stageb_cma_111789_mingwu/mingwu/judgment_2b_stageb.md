# 失败案例 stageb_cma_111789_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_111789（The Autumn Hunt，The Autumn Hunt (胡騎秋獵圖), c. 1201–4. Attributed to Chen Juzhong (Chinese, active c. 1201–1207). Album leaf, ink and color on silk; painting: 24.4 x 27.3 cm (9 5/）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中由长杆支撑、位于人马队伍上方的器物是什么？请指出其具体位置与外形特征，并说明它可能关联哪种出行传统或仪仗形制。

## 参考答案（锁定 v0）

这是由细长杆撑起的伞盖，位于画面右下部人马队伍的上方偏左处。伞面呈红褐色，横向宽展，顶部略有隆起。结合馆方所述契丹、女真盛行骑猎的背景，它可能与这类骑猎出行风尚有关，但现有材料不能确定其具体仪仗等级。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中由长杆支撑、位于人马队伍上方的器物看起来像是一个伞。它位于画面右侧，高于人马队伍。伞的具体外形特征包括其宽大的伞面、支撑伞的伞杆以及伞顶的伞帽。这种伞通常关联到中国传统出行中的仪式性队伍，可能用于节庆或重要仪式的队伍中，象征着遮阳和保护。
