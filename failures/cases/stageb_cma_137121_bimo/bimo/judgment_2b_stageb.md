# 失败案例 stageb_cma_137121_bimo（bimo）——InternVL2.5-2B

- 作品：cma_137121（Lady Xuanwen Giving Instruction on the Rites of Zhou，Lady Xuanwen Giving Instruction on the Rites of Zhou (宣文君授經圖), 1638. Chen Hongshou (Chinese, 1598/99–1652). Hanging scroll; ink and color on silk; image: 172.8 ）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣纹与周围树石在用线、墨色和设色上各有何特点？请依据可见细节比较，辨认不清之处可答“无法判断”。

## 参考答案（锁定 v0）

人物衣纹以细而匀的墨线勾出轮廓和褶纹，运笔控制谨严，对应馆方所称的“铁线描”；衣袍可见浅色、赭红和青绿等色块。周围树枝用线较曲折，部分叶丛呈较深密的点簇，石面则以轮廓线配较淡的灰赭、青绿敷染，形成与衣纹细匀勾线不同的浓淡和疏密变化。馆方将其设色风格概括为矿物颜料的明丽设色；树石的具体皴法仅凭此图无法判断。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

这幅画作中，人物衣纹运用了细腻的线条和淡雅的墨色，同时以淡彩设色，使得线条显得流畅自然。树石则使用了粗细不同的线条勾勒，墨色浓淡变化丰富，同时以淡绿、淡黄等色彩表现石质和树皮的质感，营造出自然的氛围。
