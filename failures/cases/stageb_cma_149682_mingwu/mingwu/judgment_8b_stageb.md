# 失败案例 stageb_cma_149682_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_149682（Squirrels on the Chestnut Tree，Squirrels on the Chestnut Tree (松鼠圖), 1300s. Ge Shuying (Chinese, active 1300s). Hanging scroll; ink on paper; painting:）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中尾部蓬松的小动物和枝上的带刺团状物各是什么，分别位于何处？请依据可见形态，说明这一动植物组合可联系哪类传统画题。

## 参考答案（锁定 v0）

尾部蓬松的小动物是两只松鼠：一只在画面中部偏左的枝上啃栗，另一只在画面下部、树根右侧的地面上靠近落栗。枝上的带刺团状物是栗蓬，位于画面上部的栗树枝叶间。蓬尾松鼠与栗树、栗实相配，可联系传统花鸟画中走兽与草木相结合的“栗树松鼠”题材。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的小动物是松鼠，位于画面中部偏上和下部偏下位置。枝上的带刺团状物是松果，位于画面中部偏上位置。

松鼠和松果的组合常与“松鼠捧松果”这一传统画题联系在一起，象征着丰收和吉祥。
