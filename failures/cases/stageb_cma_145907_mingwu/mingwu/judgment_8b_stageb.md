# 失败案例 stageb_cma_145907_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_145907（Lily and Butterflies，Lily and Butterflies (萱蝶圖), 1300s. Liu Shanshou (Chinese, active 1300s). Hanging scroll; ink on silk; painting: 160 x 58）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：预测称岩石周围有“几只鸟”，而参考明言仅一只鹡鸰立于石顶，数量与参考不符；并断言画中“可能指向假山造景传统”，而参考明言无法确认太湖石、馆方未说明园林叠山造景形制，该推断无依据；遗漏深色斑驳、石顶鹡鸰、太湖石无法确认只扣 strict。

## 题干

画面中轮廓凹凸、体量较大的物象是什么？请指出它的位置和形态细节，并说明这些特征可能指向何种赏玩传统或造景形制。

## 参考答案（锁定 v0）

画面下部偏右有一块体量较大的山石：轮廓凹凸、石面有深色斑驳与凹陷，一只鹡鸰立于石顶。此石形与赏石的外形特征相合，但仅凭本图与馆方描述无法确认其为太湖石；馆方亦未说明画中采用园林叠山的造景形制。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的轮廓凹凸、体量较大的物象是一块岩石。岩石位于画面的中下部，形态细节包括其不规则的轮廓和明显的凹凸起伏。岩石周围有竹子、植物和几只鸟，营造出一种自然、宁静的氛围。

这些特征可能指向中国园林中的假山造景传统。假山在园林中不仅起到装饰作用，还象征着自然山水的意境，强调人与自然的和谐。通过这种造景形式，画家表达了对自然山水的向往和追求，同时也体现了文人画中的“可居可游”理念。
