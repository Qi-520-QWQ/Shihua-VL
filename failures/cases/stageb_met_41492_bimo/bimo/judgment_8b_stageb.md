# 失败案例 stageb_met_41492_bimo（bimo）——InternVL2.5-8B

- 作品：met_41492（Hibiscus, Lotus, and Rock，Shitao (Zhu Ruoji)）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：“斜向长线较为粗壮、墨色较浓”一概而论，与参考答案“有粗有细、墨色有浓有淡”直接相悖（同 150901/152555 先例）；乙自述亦承认该概括错误（“误将斜线概括为粗浓”）。遗漏右上叶片宽灰墨面与深线、下部浓墨点块与浅空隙只扣 strict。

## 题干

右上花叶、画中斜向长线与下部块面的线条粗细、墨色浓淡和疏密安排有何差异？请根据可见细节作答，不能确认的特征可答“无法判断”。

## 参考答案（锁定 v0）

右上花瓣多以较细、较淡的线勾勒，叶片则可见较宽的灰墨面和较深的线条，花叶交叠处较密。画中斜向长线有粗有细、墨色有浓有淡，长线之间留白较多，比花叶区疏朗。下部块面以较宽的灰墨面配合粗细不一的线纹及浓墨点块，局部笔迹较密，仍保留较浅的空隙，呈现浓淡、疏密相间的效果。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画的右上花叶部分线条较为纤细，墨色较淡，排列较为密集。而画中的斜向长线则较为粗壮，墨色较浓，线条较为稀疏。下部块面的线条粗细不一，墨色较浓，线条较为密集。
