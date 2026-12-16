# 失败案例 stageb_cma_143274_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_143274（The Second Coming of the Fifth Patriarch，The Second Coming of the Fifth Patriarch (五祖再來圖), c. mid-1300s. Yintuoluo (Chinese, c. 1285-c. 1355). Section of a hands）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物身旁竖起的细长器物是什么？请指出其具体位置与顶端、杆身的可见细节，并说明它可能对应何种传统形制。

## 参考答案（锁定 v0）

画面左侧老僧身后，年轻侍者手持一根高瘦直杆竖立：杆身细直、深色，自侍者手中向上伸出，顶端有一小块深色分叉/结节状加粗；杆身无可见文字。仅凭本图与馆方描述无法确认此杆是否为带金属环的锡杖，馆方描述亦未命名此物。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的细长器物位于左侧人物身旁，竖立着。顶端似乎有一个类似鸟的装饰，杆身笔直，没有明显的细节。这种形制可能对应于传统的“如意”，如意是一种象征吉祥的器物，常用于装饰或礼仪场合。
