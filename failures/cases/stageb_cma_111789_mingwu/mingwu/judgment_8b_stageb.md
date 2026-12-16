# 失败案例 stageb_cma_111789_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_111789（The Autumn Hunt，The Autumn Hunt (胡騎秋獵圖), c. 1201–4. Attributed to Chen Juzhong (Chinese, active c. 1201–1207). Album leaf, ink and color on silk; painting: 24.4 x 27.3 cm (9 5/）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中由长杆支撑、位于人马队伍上方的器物是什么？请指出其具体位置与外形特征，并说明它可能关联哪种出行传统或仪仗形制。

## 参考答案（锁定 v0）

这是由细长杆撑起的伞盖，位于画面右下部人马队伍的上方偏左处。伞面呈红褐色，横向宽展，顶部略有隆起。结合馆方所述契丹、女真盛行骑猎的背景，它可能与这类骑猎出行风尚有关，但现有材料不能确定其具体仪仗等级。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的长杆支撑的器物位于人马队伍的上方，外形特征是一个圆形的伞盖。这种伞盖通常被称为“华盖”，是一种古代的仪仗用具，用于遮阳或象征地位。华盖常用于皇家或高官的出行，象征着尊贵和权威。

具体位置：华盖位于画面右侧，由一根长杆支撑，位于人马队伍的上方。

关联的出行传统或仪仗形制：华盖通常与古代的皇家或高官的出行有关，用于显示身份和地位。这种形制在古代中国常用于仪仗队中，以彰显尊贵和权威。
