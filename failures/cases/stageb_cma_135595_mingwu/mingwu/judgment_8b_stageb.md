# 失败案例 stageb_cma_135595_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_135595（Nine Songs，Nine Songs (九歌圖), 1361. Zhang Wo (Chinese, active c.1336–after 1364), calligraphy by Chu Huan (Chinese, active 1361). Ha）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物衣饰或随身物件有哪些可辨认的形制细节？请选一处，说明它是什么、位于画面何处，并据其形制指出可能关联的服饰或器物传统。

## 参考答案（锁定 v0）

单节中部两名人物衣饰可辨：两人均着长袍宽袖、衣带垂曳；左侧一人头戴高耸羽饰状头饰，右侧一人戴冠状帽、手持一根细长杆状物直立。此形与九歌题材所涉古楚巫觋仪式中的神巫形象相合（馆方描述称九歌为古楚国巫觋仪式之歌），但仅凭本图与馆方描述无法确认其为楚国巫觋专用祭服、冕旒冠或元代宫廷礼服。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的衣饰细节包括人物所穿的宽袖长袍，这种服饰常见于中国古代的文人或官员。衣袖宽大，衣摆较长，显示出一种典雅和庄重的风格。这种服饰传统上与唐代或宋代的官服相似，通常用于表现身份和地位。

位于画面左侧的一位人物，穿着这种宽袖长袍，衣袖宽大，衣摆较长，显示出一种典雅和庄重的风格。这种服饰传统上与唐代或宋代的官服相似，通常用于表现身份和地位。

不确定性说明：由于图像的分辨率和清晰度有限，无法完全确定所有细节，但通过衣袖和衣摆的宽大特征，可以推测其与古代官服的关联。
