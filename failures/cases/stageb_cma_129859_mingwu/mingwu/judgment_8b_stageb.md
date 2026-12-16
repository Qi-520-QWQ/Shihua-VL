# 失败案例 stageb_cma_129859_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_129859（The Haven of the Peach-Blossom Spring，The Haven of the Peach-Blossom Spring (武陵桃源圖), mid-1400s. Attributed to Shi Rui (Chinese, c. 1400-c. 1470). Album leaf; ink and slight color on silk; image: 24.）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

请辨认画中一处树木掩映的建筑，说明它是什么、位于画面何处，并结合屋顶、檐口等可见细节判断它属于哪类传统建筑形制。

## 参考答案（锁定 v0）

画面左侧中部偏下、人物聚集的小空地旁，可见一座被树木部分遮掩的村舍。它屋身低矮，屋顶呈坡状，檐口向外伸出，可谨慎判断为传统坡顶民居，与馆方所述空地周围的茅屋、村舍相符。画面细节不足以进一步确定其具体屋顶式样。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的树木掩映的建筑位于画面的左下方。从屋顶和檐口的形状来看，它属于中国传统建筑中的“歇山顶”建筑。这种建筑形式常见于宫殿、庙宇等重要建筑中，屋顶有明显的悬挑和翘角，檐口装饰有复杂的木雕。
