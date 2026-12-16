# 失败案例 stageb_cma_150728_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_150728（Bamboo in Four Seasons: Summer，Bamboo in Four Seasons: Summer, 1279–1368. China, Yuan dynasty (1271-1368). Hanging scroll; ink on silk; overall: 232.3 ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中茎干有节、叶片细长成簇的植物是什么，主要位于画面何处？请结合这些形态细节，说明它与哪类传统绘画题材相关。

## 参考答案（锁定 v0）

画中是竹子：竹干有节，细长竹叶成簇，高竹的主干主要位于画心中部和右侧，枝叶延伸至左侧。叶片受风牵引，皆偏向同一侧，与传统水墨画中的墨竹、尤其风竹题材相关。馆方指出，描绘风竹所需的笔触与技巧近于书法运笔。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的植物是竹子。主要位于画面的中央偏左位置。竹子的茎干有节，叶片细长成簇，这些形态细节与传统绘画题材“竹石”相关。竹石题材常用于表现自然景观和文人雅趣。
