# 失败案例 stageb_cma_136759_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_136759（One Hundred Children at Play，One Hundred Children at Play, 1100s–1200s. Tradition of Su Hanchen (Chinese, active c. 1101–1125), tradition of Wang Juzhen (Chinese). Album leaf; ink and color）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请辨认画面边缘由立柱与横档连续连接的一处构件，说明它是什么、位于何处，并依据结构细节判断其对应的传统建筑形制。

## 参考答案（锁定 v0）

这是庭院边缘的栏杆（勾栏），在画面上方背景和下方前景均可见，并在转角处折向连接。立柱之间设有连续横栏，下部形成长方形栏格，可辨为传统建筑中的勾栏式围护构件。仅凭画面及所给摘录，不宜进一步确定其材质或更细的营造形制名称。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画展示了一处传统建筑场景。画面边缘由立柱与横档连续连接的一处构件是“斗拱”。斗拱位于建筑物的屋檐下，由多个木构件相互叠加、支撑，起到承重和装饰的作用。根据其结构细节，可以判断这是典型的中国古代建筑形制，如宫殿、庙宇等。
