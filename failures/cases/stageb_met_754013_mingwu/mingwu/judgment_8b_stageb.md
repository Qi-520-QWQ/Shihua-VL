# 失败案例 stageb_met_754013_mingwu（mingwu）——InternVL2.5-8B

- 作品：met_754013（Red lotus and fish，Tang Guang）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中花瓣层叠、伴有阔大叶片的植物是什么？请指出其在画面中的位置和辨认细节，并说明这一物象组合可联系到何种传统绘画题材。

## 参考答案（锁定 v0）

这种植物是红莲（荷花），其中较大的一朵盛开在画面中下部偏右，中上部偏左也可见一朵红莲。其粉红至红色的花瓣层叠，伴有阔大、叶脉清楚的荷叶。莲花与下部水中的小鱼相配，可联系到花鸟画中的莲花游鱼题材。馆方说明，这一组合借“蓮”与“年”、“魚”与“餘”的谐音，寄寓“年年有餘”的新年吉意。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的植物是荷花。荷花花瓣层叠，叶片宽大，位于画面的中央偏上位置。辨认细节包括粉红色的花瓣和绿色的叶片，以及水中的莲蓬和荷叶。这一物象组合常联系到传统绘画题材“荷花图”，象征着纯洁和高雅。
