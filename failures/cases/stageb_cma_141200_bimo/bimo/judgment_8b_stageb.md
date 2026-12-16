# 失败案例 stageb_cma_141200_bimo（bimo）——InternVL2.5-8B

- 作品：cma_141200（Bodhidharma Crossing the Yangzi on a Reed，Bodhidharma Crossing the Yangzi on a Reed (蘆葉達磨圖), 1300s. China, Yuan dynasty (1271-1368). Hanging scroll; ink on paper;）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣纹与面部轮廓的用笔、墨色有何可见特点？请结合具体笔迹作答，细节不清处可答“无法判断”。

## 参考答案（锁定 v0）

人物的勾写用笔简省、墨色偏淡，整体线条呈迅疾的笔意。衣纹中，身侧袍缘可见较长的弧线，衣摆处有回曲的线迹。面部轮廓可辨部分也较淡，但细部模糊，具体起收笔和细微粗细变化无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画展示了人物衣纹与面部轮廓的用笔和墨色特点。

1. **衣纹**：
   - **用笔**：衣纹的线条流畅，笔触细腻，显示出画家对线条的熟练掌握。衣纹的线条较为柔和，没有明显的顿挫感，表现出一种自然流畅的效果。
   - **墨色**：衣纹的墨色较为均匀，没有明显的浓淡变化，显示出一种平和的色调。墨色较为淡雅，与背景的色调相协调。

2. **面部轮廓**：
   - **用笔**：面部轮廓的线条较为简练，笔触较为粗犷，显示出一种简练的风格。面部轮廓的线条较为清晰，没有过多的细节描绘，表现出一种简洁的效果。
   - **墨色**：面部轮廓的墨色较为浓重，与衣纹的墨色形成对比。墨色较为深沉，与背景的色调形成对比，突出了面部的轮廓。

综上所述，这幅画作中的人物衣纹与面部轮廓的用笔和墨色特点，表现出一种简练、自然、流畅的风格，墨色较为淡雅，与背景的色调相协调。
