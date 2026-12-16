# 失败案例 stageb_cma_147927_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_147927（Portrait of Priest Dazhi (1048–1116), Master of Law，Portrait of Priest Dazhi (1048–1116), Master of Law (大智律師元照像), 1100s. Inscribed by Liu Tao (Chinese, late 1000s–early  1100s). Hanging scroll; ink and light col）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

人物手持的长杆状物件是什么，位于画面何处？请结合其端部、杆身及握持方式等可见细节，说明它指向何种传统或器物形制。

## 参考答案（锁定 v0）

这件长杆状物是行脚僧所持的僧杖，位于画面中下部人物的右手一侧，即观者所见的左侧。杖头在人物头部的观者左旁，轮廓似有环状结构；杆身细长，由右手握持，下端延至衣摆附近。结合人物左手持钵的配置，它指向佛教行脚僧携钵持杖的传统，但图像不足以确定杖头的环数或器物材质。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的长杆状物件可能是“如意”。它位于画面中央偏右的位置，人物右手握持。如意是一种传统器物，常用于装饰或象征吉祥。其端部通常呈云状或灵芝状，杆身细长，握持方式与图中一致。
