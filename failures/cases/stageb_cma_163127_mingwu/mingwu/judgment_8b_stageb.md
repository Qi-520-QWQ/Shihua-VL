# 失败案例 stageb_cma_163127_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_163127（Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 29， (佛道主題畫冊): Album of Daoist and Buddhist Themes: Kings of Hells: Leaf 29, 1200s. China, Southern Song dynasty (1127-1279)）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

端坐人物头上的装束是什么，具有哪些可辨认的形制细节？请指出其在画面中的位置，并说明这些细节可能关联哪种服饰或礼仪传统。

## 参考答案（锁定 v0）

端坐人物戴的是一顶两侧带细长侧臂（帽翅）的帽子，两条侧臂向左右横伸。头饰位于画面上方偏左的端坐主像头顶。馆方指出其形制与宋代皇帝所戴头饰相似，因此这些细节可能关联宋代帝王服饰传统。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的端坐人物头上的装束是冠帽。从画面中可以看到，人物头戴高耸的冠帽，帽顶有明显的装饰物，帽檐较宽。这种冠帽可能与古代中国的官服或礼仪服饰有关，通常用于表示身份和地位。

在画面中，端坐人物位于中央位置，周围有其他人物和建筑装饰。这种冠帽的形制细节可能与古代中国的官服或礼仪服饰有关，如唐代的朝服或宋代的冠帽。

不确定性说明：由于图像的年代久远，细节可能存在一定的模糊或磨损，因此具体冠帽的形制和用途可能需要进一步的历史文献或专家鉴定来确认。
