# 失败案例 stageb_cma_139448_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_139448（Poetic Feeling in a Thatched Pavilion，Poetic Feeling in a Thatched Pavilion (草亭詩意), 1347. Wu Zhen (Chinese, 1280–1354). Handscroll; ink on paper; painting: 24 x 99.9 cm (9 7/16 x 39 5/16 in.); overa）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中的小型建筑有哪些可辨认的屋顶或围合细节？请指出它是什么、位于画面何处，并据可见特征判断它对应的传统建筑形制。

## 参考答案（锁定 v0）

画心中部偏下、靠近水岸林木处，可辨出一座小型茅亭。亭顶呈坡状，檐下空间较为开敞，未见完整实墙围合；据这些可见特征，可辨作传统草亭（茅亭）一类，但不宜进一步细定屋顶制式。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的小型建筑位于画面的右侧，可以看到其屋顶为典型的歇山顶，屋檐翘起，有明显的飞檐。这种屋顶形式常见于中国传统建筑中，通常用于庙宇、园林中的亭台等。建筑周围有树木环绕，显得幽静雅致。
