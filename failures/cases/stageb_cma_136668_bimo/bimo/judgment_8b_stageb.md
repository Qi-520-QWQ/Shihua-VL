# 失败案例 stageb_cma_136668_bimo（bimo）——InternVL2.5-8B

- 作品：cma_136668（The Lantern Night Excursion of Zhong Kui，The Lantern Night Excursion of Zhong Kui (鍾馗元夜出遊圖), late 1200s–early 1300s. Yan Hui (Chinese, active 1270–1310). Handscr）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物轮廓和衣褶的用线、墨色浓淡以及人物间的疏密安排，有哪些可见特点？请依据画面细节作答，看不清的部分可答“无法判断”。

## 参考答案（锁定 v0）

从所给缩小图看，人物轮廓多由较细的线迹勾出，衣褶的细部用笔无法判断。墨色整体偏淡，局部人物线迹相对较深。人物沿画卷横向展开，有相邻较近的小组，也有较宽的空白间隔，形成疏密变化。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画展示了以下特点：

1. **人物轮廓**：人物轮廓线条流畅，具有明显的中国画风格，线条粗细变化自然，表现出人物的动态和姿态。

2. **衣褶用线**：衣褶线条细腻，墨色浓淡变化丰富，表现出衣物的质感和层次感。线条的疏密安排得当，使人物显得生动。

3. **墨色浓淡**：墨色运用上，有明显的浓淡变化，增强了画面的立体感和空间感。

4. **人物间的疏密安排**：人物之间的疏密安排合理，既有密集的群体，也有单独的人物，使画面富有节奏感。

这些特点共同构成了画面的整体美感，展示了中国古画的独特魅力。
