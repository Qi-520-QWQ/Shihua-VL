# 失败案例 stageb_cma_135595_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_135595（Nine Songs，Nine Songs (九歌圖), 1361. Zhang Wo (Chinese, active c.1336–after 1364), calligraphy by Chu Huan (Chinese, active 1361). Ha）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物衣饰或随身物件有哪些可辨认的形制细节？请选一处，说明它是什么、位于画面何处，并据其形制指出可能关联的服饰或器物传统。

## 参考答案（锁定 v0）

单节中部两名人物衣饰可辨：两人均着长袍宽袖、衣带垂曳；左侧一人头戴高耸羽饰状头饰，右侧一人戴冠状帽、手持一根细长杆状物直立。此形与九歌题材所涉古楚巫觋仪式中的神巫形象相合（馆方描述称九歌为古楚国巫觋仪式之歌），但仅凭本图与馆方描述无法确认其为楚国巫觋专用祭服、冕旒冠或元代宫廷礼服。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

这幅画描绘了《洛神赋图》，是曹植的著名作品之一。画面中的人物穿着古代华服，衣饰上可见细节，如衣褶的褶皱和衣料的质地。人物头戴冠冕，手持扇子，这些元素反映了汉代贵族的服饰特点。

服饰关联：人物所穿华服体现了汉代贵族的典型服饰风格，特别是冠冕和扇子的形制，这些物品在汉代常用于身份象征和礼仪用途。
