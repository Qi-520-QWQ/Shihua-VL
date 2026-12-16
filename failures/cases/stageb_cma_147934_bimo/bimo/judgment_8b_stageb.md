# 失败案例 stageb_cma_147934_bimo（bimo）——InternVL2.5-8B

- 作品：cma_147934（Buddha Amitābha with Two Attending Bodhisattvas，Buddha Amitābha with Two Attending Bodhisattvas, 1200s. China, Southern Song dynasty (1127–1279). Hanging scroll; ink and color on silk; painting: 134 x 79.7 cm）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物轮廓与衣纹的线条有哪些可见特点，它们与设色如何配合？请结合局部说明，辨认不清的笔墨细节可答“无法判断”。

## 参考答案（锁定 v0）

从当前图像看，人物面部、手部的轮廓线较细；中央人物画面左侧的下垂衣片及下裳，可见成组、重复的弧曲褶线。衣袍以红色和暗绿色等设色相配，轮廓与衣纹仍可辨，线条与色面共同区分衣片、表现褶皱的垂落。具体起收笔、提按变化及墨色层次，仅凭此图无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画的轮廓与衣纹线条具有以下特点：

1. **线条特点**：
   - 线条流畅，富有韵律感，表现出人物动态的优雅。
   - 衣纹线条细腻，有明显的转折和起伏，表现出衣物的质感和层次。

2. **设色配合**：
   - 线条与设色相得益彰，线条的起伏与颜色的深浅变化相呼应，增强了画面的立体感和层次感。
   - 衣纹的线条与衣物的颜色搭配协调，如红色和金色的搭配，显得华丽而庄重。

3. **局部说明**：
   - 人物的面部和手部线条细腻，与面部和手部的颜色过渡自然，表现出人物的表情和动作。
   - 衣物的线条与衣物的颜色相呼应，如红色衣物的线条较为粗重，与红色衣物的颜色相协调。

综上所述，这幅画的线条与设色配合得当，线条的流畅与颜色的深浅变化相得益彰，增强了画面的立体感和层次感。
