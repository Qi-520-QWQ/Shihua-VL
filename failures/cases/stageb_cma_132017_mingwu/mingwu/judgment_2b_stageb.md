# 失败案例 stageb_cma_132017_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_132017（Pine Wind from Myriad Villages，Pine Wind from Myriad Villages (萬壑松風圖), late 1600s–1718. Wu Li (Chinese, 1632–1718). Hanging scroll; ink and light color on paper; image: 109.5 x 25.9 cm (43 1/）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中下部林木间可辨认出哪些人工构筑物？请说明它们是什么、各在画面何处，并依据可见细节指出其关联的传统建筑或设施形制。

## 参考答案（锁定 v0）

画面中段略偏右、山脚的林隙中有一处亭阁状小建筑，可见向外伸出的屋檐及檐下支柱，与传统亭阁的柱架承顶外形相合。中下部右侧林间有一组房舍，倾斜的屋面与檐口轮廓显示出坡屋顶房屋的形制。房舍左下方可见带栏的曲折窄通道，形似栏桥或桥道；左下水边另有小桥，窄桥面跨过水面，可与传统的小型跨水通行设施相联系。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面中下部林木间可辨认出人工构筑物如房屋和桥梁。房屋位于画面中部偏右，呈现为屋顶有翘角的建筑，可能是传统的中式房屋。桥梁横跨画面下部，连接两岸，形制为拱桥，常见于古代桥梁设计，用于跨越河流或道路。这些构筑物与自然环境和谐共存，体现了人与自然的融合。
