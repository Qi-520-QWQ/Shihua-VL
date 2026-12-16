# 失败案例 stageb_cma_137121_bimo（bimo）——InternVL2.5-8B

- 作品：cma_137121（Lady Xuanwen Giving Instruction on the Rites of Zhou，Lady Xuanwen Giving Instruction on the Rites of Zhou (宣文君授經圖), 1638. Chen Hongshou (Chinese, 1598/99–1652). Hanging scroll; ink and color on silk; image: 172.8 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物衣纹与周围树石在用线、墨色和设色上各有何特点？请依据可见细节比较，辨认不清之处可答“无法判断”。

## 参考答案（锁定 v0）

人物衣纹以细而匀的墨线勾出轮廓和褶纹，运笔控制谨严，对应馆方所称的“铁线描”；衣袍可见浅色、赭红和青绿等色块。周围树枝用线较曲折，部分叶丛呈较深密的点簇，石面则以轮廓线配较淡的灰赭、青绿敷染，形成与衣纹细匀勾线不同的浓淡和疏密变化。馆方将其设色风格概括为矿物颜料的明丽设色；树石的具体皴法仅凭此图无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅中国古画展示了人物衣纹与周围树石在用线、墨色和设色上的特点：

1. **人物衣纹**：
   - **用线**：人物衣纹线条流畅，细腻，富有韵律感，表现出衣物的质感和动态。
   - **墨色**：墨色浓淡相间，层次分明，突显出衣物的层次感和立体感。
   - **设色**：设色柔和，以淡雅的色调为主，与人物肤色和衣纹形成对比，使人物形象更加鲜明。

2. **周围树石**：
   - **用线**：树石的线条较为简练，但富有力度，表现出树木的坚韧和石头的坚硬。
   - **墨色**：墨色较重，层次丰富，表现出树石的质感和立体感。
   - **设色**：设色较为简朴，以墨色为主，辅以淡绿和淡蓝，使树石显得古朴自然。

通过这些特点，可以看出画作在表现人物和自然景物时，注重线条的流畅和墨色的层次，设色则以淡雅为主，营造出一种和谐、宁静的氛围。
