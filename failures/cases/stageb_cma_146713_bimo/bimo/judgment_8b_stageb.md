# 失败案例 stageb_cma_146713_bimo（bimo）——InternVL2.5-8B

- 作品：cma_146713（White-Robed Guanyin，White-Robed Guanyin (白衣觀音), late 1200s. Attributed to Zhang Yuehu (Chinese, active 1200s). Hanging scroll; ink on paper; painting: 104.5 x 42.2 cm (41 1/8 x 16 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣纹、周围枝叶与岩石的用线和墨色有何可见差异？请依据画面痕迹作答，无法辨清的部分可答“无法判断”。

## 参考答案（锁定 v0）

人物衣纹以较细、连贯而有转折的线条勾勒，衣面大多浅淡。枝叶多呈细长尖锐、斜向交错的笔痕，外围部分叶丛墨色较浓，头光内的竹影则较淡。岩石轮廓较不规则，表面可见斑驳的浓淡墨块，局部墨色明显重于衣面。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的衣纹、枝叶和岩石在用线和墨色上存在明显差异。

1. **衣纹**：衣纹部分线条较为细腻，墨色较淡，显得柔和流畅。衣纹的线条较为纤细，表现出衣物的轻盈和柔软。

2. **周围枝叶**：枝叶部分线条较为粗重，墨色较浓，显得有力而生动。枝叶的线条较为粗壮，表现出竹子的坚韧和挺拔。

3. **岩石**：岩石部分线条较为粗重，墨色较浓，显得坚硬而稳重。岩石的线条较为粗壮，表现出岩石的坚硬和稳重。

这些差异使得画面中的不同元素在视觉上具有明显的层次感，衣纹的柔和与枝叶、岩石的刚劲形成对比，增强了画面的立体感和生动性。
