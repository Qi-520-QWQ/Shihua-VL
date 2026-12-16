# 失败案例 stageb_cma_132908_mingwu（mingwu）——MiniCPM-V-2_6-int4

- 作品：cma_132908（Landscape after Guo Zhongshu，Landscape after Guo Zhongshu (仿郭忠恕山水), c. 1680–1705. Bada Shanren (Chinese, 1626–1705). Hanging scroll; ink on paper; pa）
- 考生模型：MiniCPM-V-2_6-int4（T4 GPU，int4，max_num=9；详见 prediction_minicpm_v26_int4_stageb.json）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面山间可辨认出哪些人工构筑物？请选择一处，说明它是什么、在画面何处，并结合轮廓细节判断其可能对应的传统建筑形制。

## 参考答案（锁定 v0）

画面山间可辨出小型屋舍，左上山头还有亭屋状构筑物。以画面左下部树丛旁的小屋为例，屋顶由斜线勾出起坡轮廓，檐下可见表示屋身的短竖线。它可能对应双坡顶的小型屋舍，但轮廓简略，不能据此确定更细的屋顶制式。

## MiniCPM 回答（全文见 prediction_minicpm_v26_int4_stageb.json）

画面中可辨认出的山间人工构筑物包括：

1. 山腰上的建筑群：在画面的中部，可以看到一些建筑物依山而建，这些可能是古代的村落或寺庙。它们的轮廓显示出典型的中国古代建筑风格，如屋顶的翘角和墙体的布局。

2. 山脚下的房屋：在画面的左下角，可以看到一些房屋，可能是村民的住所。这些房屋的轮廓显示出传统的中国民居建筑，如瓦顶和墙体的排列。

3. 悬崖上的建筑：在画面的右下角，可以看到一些建筑依附在悬崖上。这些可能是古代的观景台或防御建筑，显示出中国古代建筑在险峻地形上的巧妙利用。

这些人工构筑物的轮廓细节和位置，都显示出它们是古代中国建筑的一部分，反映了中国古代建筑师在自然环境中的巧妙设计和利用。
