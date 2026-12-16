# 失败案例 stageb_cma_135595_mingwu（mingwu）——MiniCPM-V-2_6-int4

- 作品：cma_135595（Nine Songs，Nine Songs (九歌圖), 1361. Zhang Wo (Chinese, active c.1336–after 1364), calligraphy by Chu Huan (Chinese, active 1361). Ha）
- 考生模型：MiniCPM-V-2_6-int4（T4 GPU，int4，max_num=9；详见 prediction_minicpm_v26_int4_stageb.json）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物衣饰或随身物件有哪些可辨认的形制细节？请选一处，说明它是什么、位于画面何处，并据其形制指出可能关联的服饰或器物传统。

## 参考答案（锁定 v0）

单节中部两名人物衣饰可辨：两人均着长袍宽袖、衣带垂曳；左侧一人头戴高耸羽饰状头饰，右侧一人戴冠状帽、手持一根细长杆状物直立。此形与九歌题材所涉古楚巫觋仪式中的神巫形象相合（馆方描述称九歌为古楚国巫觋仪式之歌），但仅凭本图与馆方描述无法确认其为楚国巫觋专用祭服、冕旒冠或元代宫廷礼服。

## MiniCPM 回答（全文见 prediction_minicpm_v26_int4_stageb.json）

在第四个面板中，有一个可辨认的形制细节，即一个手持乐器的人物。这个人物穿着长袍，袖口宽大，这是中国古代服饰的典型特征，尤其是在汉代和唐代。乐器的形状类似于琵琶，这表明这个人物可能代表了一个音乐家或与音乐相关的文化人物。琵琶是中国传统乐器，表明这个人物可能与古代中国的文化或艺术传统有关。
