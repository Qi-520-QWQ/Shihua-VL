# 失败案例 stageb_cma_150730_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_150730（Tao Yuanming's Return Home，Tao Yuanming's Return Home (歸去來辭圖), 1300s. China, Yuan dynasty (1271-1368). Handscroll; ink and slight color on silk; image: 34.6 x 566.4 cm (13 5/8 x 223 in.);）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中带屋顶与栏杆的构筑物是什么，位于何处？请依据可见细节，说明它对应何种传统建筑形制。

## 参考答案（锁定 v0）

该构筑物可辨为山亭（凉亭），位于画卷左端上方的山头高处。亭顶中央收尖，由立柱承托，亭身周围设栏而未见封闭墙体，呈传统开敞式亭子的形制。此卷连续叙事从右侧开始，所问山亭处在靠左的山水场景中。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的带屋顶与栏杆的构筑物位于左上角，位于山丘之上。它对应的是中国传统建筑中的“楼阁”。楼阁通常建在高处，用于观赏风景或作为宗教、文化活动的场所。
