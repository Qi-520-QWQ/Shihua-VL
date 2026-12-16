# 失败案例 stageb_cma_135430_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_135430（Dragon; Tiger，Dragon; Tiger (龍虎圖), c. 1250–79. Fachang Muqi (Chinese, 1220–1280). Pair of hanging scrolls; ink on silk; painting: 125.2 x 57.2 cm (49 5/16 x 22 1/2 in.); over）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

两幅画心中的主要形象分别是什么，位于何处？请根据可辨认的头部、躯体或尾部细节，说明二者并置可联系到何种传统图像组合。

## 参考答案（锁定 v0）

按原图排列，左幅的主要形象是近景中的虎，躯体厚重，低头舐爪，尾巴卷曲在前景。右幅的主要形象是龙，处于波涛与云雾层叠的背景中，较亮的龙首从暗处显出，细窄的身躯蜿蜒如蛇。二者并置为龙虎配对，可联系到阴阳对立而互补的观念。在原有禅宗语境中，这对画轴可能分列一幅中央图像的两侧，如观音菩萨像。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

两幅画心中的主要形象分别是猫和龙。

1. **左边的画**：
   - 主要形象：猫
   - 位置：画面中央
   - 细节：头部和躯体清晰可见，猫蜷缩在草丛中。

2. **右边的画**：
   - 主要形象：龙
   - 位置：画面中央
   - 细节：龙的身体蜿蜒，头部和部分躯体可见，龙在云雾中盘旋。

**联系**：
- 猫和龙并置可能联系到“龙凤呈祥”的传统图像组合。在中国传统文化中，龙和凤象征吉祥和幸福，而猫有时也被视为吉祥物。这种组合可能象征着和谐与美好。

不确定性：
- 由于图像细节有限，无法完全确定猫和龙的具体种类或具体象征意义。
