# 失败案例 stageb_cma_147934_bimo（bimo）——InternVL2.5-2B

- 作品：cma_147934（Buddha Amitābha with Two Attending Bodhisattvas，Buddha Amitābha with Two Attending Bodhisattvas, 1200s. China, Southern Song dynasty (1127–1279). Hanging scroll; ink and color on silk; painting: 134 x 79.7 cm）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物轮廓与衣纹的线条有哪些可见特点，它们与设色如何配合？请结合局部说明，辨认不清的笔墨细节可答“无法判断”。

## 参考答案（锁定 v0）

从当前图像看，人物面部、手部的轮廓线较细；中央人物画面左侧的下垂衣片及下裳，可见成组、重复的弧曲褶线。衣袍以红色和暗绿色等设色相配，轮廓与衣纹仍可辨，线条与色面共同区分衣片、表现褶皱的垂落。具体起收笔、提按变化及墨色层次，仅凭此图无法判断。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

这幅画描绘了三位古代人物，他们的衣纹线条流畅且富有变化，显示出画家高超的技艺。人物的轮廓清晰，衣褶的线条细腻，表现出动态感。

设色方面，人物服饰主要采用暖色调，背景则以冷色为主，形成鲜明对比。服饰的红色和金色相互映衬，使人物突出，而背景的深棕色则使画面更加沉稳。

整体来看，设色和线条的配合使画面既有层次感，又富有历史感。衣纹的细腻描绘和背景的对比，使人物更加立体，画面更加生动。
