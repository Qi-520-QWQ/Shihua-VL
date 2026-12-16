# 失败案例 stageb_cma_140155_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_140155（The Woodcutter of Luofu，The Woodcutter of Luofu (羅浮山樵圖), 1366. Chen Ruyan (Chinese, c. 1331–1371). Hanging scroll; ink on silk; painting: 107.2 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中林木掩映处的人工构筑物是什么，具体位于何处？请根据其可见的轮廓与结构细节，说明它可能对应哪类传统建筑或设施形制。

## 参考答案（锁定 v0）

画幅左侧中部的山腰林木间，可见一处横向伸展的小桥状构筑物。它的轮廓窄长，可辨出栏杆状横线和间隔排列的短竖线，因此较像带护栏的山间小桥一类设施。具体用材和更细的桥梁形制，单凭此图无法确认。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的林木掩映处有一个人工构筑物，看起来像是一个亭子。它位于画面的中下部，被树木环绕，位于山石之间。

从其可见的轮廓和结构细节来看，这个亭子可能对应中国传统建筑中的“八角亭”或“六角亭”。这种亭子通常有多个角，并且结构较为简单，适合在山林间作为休憩场所。

不确定性说明：由于图像的分辨率和细节有限，具体建筑类型可能存在一定的不确定性。
