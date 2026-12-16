# 失败案例 stageb_cma_149791_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149791（Mt. Qingbian，Mt. Qingbian (青弁圖), 1617. Dong Qichang (Chinese, 1555–1636). Hanging scroll; ink on paper; painting: 225 x 67.6 cm (88 9/16 x 26 5/8 in.); overall: 355 x 92.7 c）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中林木间露出的小型构筑物是什么？请指出它的具体位置，并结合可见轮廓与结构，说明它可能属于哪类传统建筑形制。

## 参考答案（锁定 v0）

林间露出的似是一座小亭，位于画幅左缘中部偏下、主山体左侧的树丛内，紧贴左边界。可见倾斜的屋顶轮廓和其下的竖向框架线条，因而可能属于单层坡顶的亭榭式建筑。部分结构被林木遮挡，不能据此确定具体的屋顶形制。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的小型构筑物位于画面中央偏上的位置，位于山丘的顶部。从可见的轮廓和结构来看，它可能属于中国传统建筑中的“亭”或“楼阁”。

1. **位置**：位于画面中央偏上的山丘顶部。
2. **建筑形制**：
   - **亭**：通常为开放式的建筑，四周有柱支撑，顶部为顶盖，常见于园林中供人休息或观赏风景。
   - **楼阁**：多层建筑，有明显的层叠结构，可能用于观景或居住。

由于画作细节有限，具体是亭还是楼阁难以确定，但两者都符合其位置和结构特征。
