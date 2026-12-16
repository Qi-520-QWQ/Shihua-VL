# 失败案例 stageb_cma_138688_bimo（bimo）——InternVL2.5-8B

- 作品：cma_138688（Zhao Mengfu Writing the Heart (Hridaya) Sutra in Exchange for Tea，Zhao Mengfu Writing the Heart (Hridaya) Sutra in Exchange for Tea, 1542–43. Qiu Ying (Chinese, 1494–1552). Handscroll; i）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣纹、树干与坡岸在线条粗细及墨色、设色浓淡上有哪些可见差异？请举局部细节说明，辨不清的部分可答“无法判断”。

## 参考答案（锁定 v0）

右侧案旁浅衣人物的衣纹是较细的深色线，衣面设色很淡。树干的轮廓及纵向深色笔痕比衣纹显得粗重，干身的浅褐色与较深的边缘形成对比。画幅下缘坡岸的边线较细，坡面可见淡绿、赭褐色块，局部夹有较深的短笔痕。细小衣纹和坡岸笔痕的起收、提按，受图像清晰度限制，无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画在人物衣纹、树干与坡岸的线条粗细及墨色、设色浓淡上有明显的差异。

1. **人物衣纹**：
   - 人物衣纹的线条较为纤细，墨色较淡，显得轻盈流畅。
   - 衣纹的设色也较为淡雅，与背景的色调相协调。

2. **树干**：
   - 树干的线条较为粗壮，墨色较浓，显得有力而稳重。
   - 树干上的纹理清晰，设色较为深沉，与背景形成对比。

3. **坡岸**：
   - 坡岸的线条较为柔和，墨色较淡，显得自然流畅。
   - 坡岸的设色较为浅淡，与背景的色调相融合，显得和谐统一。

这些差异使得画面在整体上既有层次感，又富有变化，体现了画家的高超技艺。
