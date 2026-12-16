# 失败案例 stageb_met_49127_mingwu（mingwu）——InternVL2.5-8B

- 作品：met_49127（Dragon Pine on Mount Huang，Unidentified artist）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：“位于画面中央偏上”与参考答案“中部偏左的峭壁顶端及崖侧”在横纵两轴均相悖，原图目检证实松树在中部偏左崖顶、枝叶垂向中下部；“坚韧长寿”象征为通用语，不计。遗漏黄山奇松、蟠龙松式、仿弘仁及花鸟题材归入只扣 strict。

## 题干

画面中枝干盘曲、枝端细叶成簇的植物是什么，位于何处，又体现了怎样的传统树木造型？请以可见的枝叶细节为依据作答。

## 参考答案（锁定 v0）

画中是黄山的松树，位于画面中部偏左的峭壁顶端及崖侧。其树干粗劲、盘曲扭折，枝端细长如针的叶子密集成簇，形态可读作传统的“蟠龙松”式苍劲古松造型。本件为仿弘仁的松石单景，按本次题材口径记作花鸟。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的植物是松树，位于画面的中央偏上位置。松树的枝干盘曲，枝端细叶成簇，体现了传统树木造型中的“虬枝盘曲”和“松叶如针”的特点。这种造型常见于中国山水画中，象征着坚韧和长寿。
