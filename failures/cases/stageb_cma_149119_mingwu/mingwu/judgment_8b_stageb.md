# 失败案例 stageb_cma_149119_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149119（Sericulture (The Process of Making Silk)，Sericulture (The Process of Making Silk) (耕織圖), early 1200s. Attributed to Liang Kai (Chinese, mid-1100s–early 1200s). Handscroll; ink and color on silk; first ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中屋舍的屋顶或支撑构件有哪些可辨认的形制细节？任选一项，指出它是什么、位于何处，并据可见特征判断它可能对应的传统建筑做法。

## 参考答案（锁定 v0）

画面左侧那组敞屋的前沿檐下，可见竖向立柱及其上方的横向构件，柱间呈开敞状态。这一柱梁组合可能表现传统建筑以梁柱承托屋顶的构架做法；仅凭可见轮廓，还不能确认具体的梁架或节点形式。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画展示了屋舍的屋顶和支撑构件。从图中可以看到，屋舍的屋顶有明显的翘角，并且使用了斗拱作为支撑构件。

1. **翘角**：屋檐的角部向上翘起，这是典型的中国古代建筑风格，常见于宫殿、庙宇等重要建筑。翘角不仅美观，还具有排水和防风的功能。

2. **斗拱**：位于屋檐下方，支撑着屋檐的重量。斗拱是中国传统建筑中特有的木构件，由多个木块和木条组成，通过榫卯结构连接，具有承重和装饰的双重功能。斗拱的使用通常出现在重要建筑中，如宫殿、庙宇等。

这些特征表明，这幅画中的建筑可能对应于中国古代的传统建筑做法，如宫殿、庙宇等重要建筑。
