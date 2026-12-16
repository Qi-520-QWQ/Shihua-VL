# 失败案例 stageb_cma_132015_bimo（bimo）——InternVL2.5-2B

- 作品：cma_132015（The Poet Lin Bu Wandering in the Moonlight，The Poet Lin Bu Wandering in the Moonlight (陪月閒行圖), late 1400s. Du Jin (Chinese, 1446–c. 1519). Hanging scroll; ink and color on paper; image: 156.4 x 72.4 cm (）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

树枝、山石与人物衣纹在用线和墨色浓淡上有何不同？请依据可见笔迹作比较，细节不清处可答“无法判断”。

## 参考答案（锁定 v0）

树枝的线条粗细不一、转折较明显，墨色有浓淡变化。山石可见点笔、短笔和较宽的墨面，较深的笔迹与淡墨相间。人物衣纹则主要用较细、相对连贯的长线勾勒，整体墨色较淡，相比树石少见密集的深色点笔。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

树枝用墨色淡，线条细长，表现出枝干的柔曲和轻盈。山石用浓墨勾勒，墨色较重，表现出其坚硬和厚重。人物衣纹用淡墨勾勒，线条较为松弛，表现出衣料的飘逸和柔软。细节不清处，回答“无法判断”。
