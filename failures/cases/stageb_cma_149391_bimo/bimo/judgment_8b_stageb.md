# 失败案例 stageb_cma_149391_bimo（bimo）——InternVL2.5-8B

- 作品：cma_149391（White-Robed Guanyin，White-Robed Guanyin (白衣觀音), late 1200s–early 1300s. Copy after Jueji Yongzhong (Chinese, active around 1300), Zhongfeng Mingben (Chinese, 1263–1323). Hanging sc）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物面部与衣纹的线条在粗细、转折和浓淡上有何异同？请依据可见笔迹作答，难以辨清之处可答“无法判断”。

## 参考答案（锁定 v0）

面部与衣纹总体都以细线勾勒，面部线迹较轻细、浅淡，衣纹则较深、较清楚。衣纹多用较长的曲线，在衣褶叠转处可见弯曲、回转；面部五官线较短，细部的转折和粗细起伏在此图中难以辨清，无法判断。馆方说明面部以金精细描绘，因此其浅色线迹不宜直接说成淡墨。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的面部线条较为纤细，转折柔和，显得细腻。衣纹线条则较为粗重，转折明显，表现出较强的动感和质感。两者在粗细和转折上存在明显差异。
