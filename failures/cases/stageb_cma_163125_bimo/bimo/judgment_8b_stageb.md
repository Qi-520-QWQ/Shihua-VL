# 失败案例 stageb_cma_163125_bimo（bimo）——InternVL2.5-8B

- 作品：cma_163125（Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 27， (佛道主題畫冊): Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 27, 1200s. China, Southern Song dynasty (1127-1279). Album; ink on paper; painting: 34.1 x ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣褶与周围卷曲线条在粗细、转折和墨色浓淡上有哪些可见特点？请依据画面作答，无法辨清之处可答“无法判断”。

## 参考答案（锁定 v0）

人物衣褶与周围卷曲线条大多偏细，粗细变化总体不明显。衣褶中可见较长的弧线及局部折角，周围卷曲线则多呈圆弧、回旋，转弯较圆缓。可见墨色整体较淡，局部线迹稍深；浅淡模糊处的细微粗细和浓淡变化无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画展示了人物衣褶和周围卷曲线条的独特特点。

1. **粗细**：
   - 衣褶线条较为纤细，表现出柔和的质感。
   - 卷曲线条则相对较粗，显得更为有力。

2. **转折**：
   - 衣褶线条在转折处较为平滑，没有明显的棱角。
   - 卷曲线条在转折处较为明显，有明显的曲线变化。

3. **墨色浓淡**：
   - 衣褶线条墨色较淡，显得轻盈。
   - 卷曲线条墨色较浓，显得厚重。

这些特点共同营造出一种动态和层次感，使画面更具立体感和生动性。
