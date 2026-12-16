# 失败案例 stageb_cma_139831_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_139831（Travelers in Autumn Mountains，Travelers in Autumn Mountains, 1300–50. Sheng Mou (Chinese, active c. 1310–1350). Album leaf; ink and slight color on silk; image: 24.4 x 26.5 cm (9 5/8 x 10 7/）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请选择画幅边缘的一处朱红色标记，说明它是什么、位于画面何处，并据其轮廓和内部布局判断它指向何种传统形制或使用习惯。

## 参考答案（锁定 v0）

选择画心右上方、靠近右侧边缘的朱红色印记，它可辨为印章的钤印。其外廓上下鼓出、中部收腰，内部印文纵向排列，指向葫芦形异形印的形制。仅凭画面不能确认印主，也不能确定它是作者印还是鉴藏印。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画作边缘的朱红色标记是一个印章。印章位于画面的左下角，靠近边缘。根据其轮廓和内部布局，这个印章可能指向传统的中国书画印章。印章通常用于艺术家的签名或作品鉴定，表明作品的作者或收藏者。这种印章在中国书画中是一种常见的传统形式，用于增加作品的艺术价值和真实性。
