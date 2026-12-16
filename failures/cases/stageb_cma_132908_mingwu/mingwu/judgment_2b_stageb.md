# 失败案例 stageb_cma_132908_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_132908（Landscape after Guo Zhongshu，Landscape after Guo Zhongshu (仿郭忠恕山水), c. 1680–1705. Bada Shanren (Chinese, 1626–1705). Hanging scroll; ink on paper; pa）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面山间可辨认出哪些人工构筑物？请选择一处，说明它是什么、在画面何处，并结合轮廓细节判断其可能对应的传统建筑形制。

## 参考答案（锁定 v0）

画面山间可辨出小型屋舍，左上山头还有亭屋状构筑物。以画面左下部树丛旁的小屋为例，屋顶由斜线勾出起坡轮廓，檐下可见表示屋身的短竖线。它可能对应双坡顶的小型屋舍，但轮廓简略，不能据此确定更细的屋顶制式。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

在这幅画中，山间可以辨认出一些人工构筑物，例如位于画面中上部的一座小庙。它位于山脊处，庙宇的轮廓呈现出较为典型的中国古代建筑风格，屋顶线条较陡，庙宇周围有明显的墙体和入口。
