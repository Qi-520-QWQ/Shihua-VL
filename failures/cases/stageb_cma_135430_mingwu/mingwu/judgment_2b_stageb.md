# 失败案例 stageb_cma_135430_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_135430（Dragon; Tiger，Dragon; Tiger (龍虎圖), c. 1250–79. Fachang Muqi (Chinese, 1220–1280). Pair of hanging scrolls; ink on silk; painting: 125.2 x 57.2 cm (49 5/16 x 22 1/2 in.); over）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

两幅画心中的主要形象分别是什么，位于何处？请根据可辨认的头部、躯体或尾部细节，说明二者并置可联系到何种传统图像组合。

## 参考答案（锁定 v0）

按原图排列，左幅的主要形象是近景中的虎，躯体厚重，低头舐爪，尾巴卷曲在前景。右幅的主要形象是龙，处于波涛与云雾层叠的背景中，较亮的龙首从暗处显出，细窄的身躯蜿蜒如蛇。二者并置为龙虎配对，可联系到阴阳对立而互补的观念。在原有禅宗语境中，这对画轴可能分列一幅中央图像的两侧，如观音菩萨像。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

这两幅画中的主要形象分别是虎和龙的形象。虎位于左侧画作中，而龙位于右侧画作中。虎的特征包括其凶猛的姿态和咆哮的表情，而龙则被描绘为威严和祥瑞的象征。龙通常与祥瑞和权力联系在一起，而虎则象征着力量和威慑。这种组合可以联系到传统的“虎龙图”，这种组合在东亚文化中很常见，象征着权力和保护。
