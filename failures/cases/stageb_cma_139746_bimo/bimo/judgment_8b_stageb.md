# 失败案例 stageb_cma_139746_bimo（bimo）——InternVL2.5-8B

- 作品：cma_139746（Bamboo, Rocks, and Lonely Orchids，Bamboo, Rocks, and Lonely Orchids (竹石幽蘭圖), 1271–1368. Zhao Mengfu (Chinese, 1254–1322). Handscroll; ink on paper; mounte）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面右侧绘画部分的线条粗细、墨色浓淡与疏密布局有哪些可见特点？请结合具体部位说明，难以辨别的细节可答“无法判断”。

## 参考答案（锁定 v0）

右端画心中，石块轮廓用笔干涩，笔迹有断续露白的飞白效果；竹兰以疾笔绘写，细长枝叶线与竹叶较宽的笔痕形成粗细对比。墨色上，部分石块线条较淡，竹叶成簇处较深。疏密上，枝叶交叠处较密，枝条之间留白较多；所附画心很小，单片叶子的细微笔锋无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画的右侧绘画部分展示了以下特点：

1. **线条粗细**：线条粗细变化明显，有的地方线条较粗，有的地方较细。例如，竹子部分，细线用于表现竹叶，粗线用于表现竹干。

2. **墨色浓淡**：墨色浓淡对比强烈，有的地方墨色较浓，有的地方较淡。例如，岩石部分，浓墨用于表现岩石的阴影，淡墨用于表现岩石的亮面。

3. **疏密布局**：整体布局疏密有致，有的地方密集，有的地方稀疏。例如，竹子部分，竹叶密集，竹干稀疏，形成对比。

这些特点共同构成了画面的层次感和立体感，使画面更具生动性和艺术性。
