# 失败案例 stageb_met_754013_bimo（bimo）——InternVL2.5-8B

- 作品：met_754013（Red lotus and fish，Tang Guang）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

花瓣边缘、叶脉的线条与花叶内部的颜色浓淡过渡各有什么可见特点？请依据画面说明用笔或敷色特点，不能确定的部分可答“无法判断”。

## 参考答案（锁定 v0）

花瓣边缘可见细窄的红色线状轮廓；叶脉多以较浅的细线显出，呈放射、分叉的走势。部分花瓣的瓣尖、瓣缘红色较浓，向较浅的瓣内逐渐过渡；荷叶的灰绿色也有深浅变化，色调衔接总体较柔和。就可见效果而言，线条处理较细致，敷色有浓淡渐变，但具体敷色遍数无法判断。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画中的花瓣边缘和叶脉线条细腻，显示出精细的笔触。花瓣内部的颜色过渡自然，从边缘的深红色逐渐变淡，内部颜色较浅，表现出柔和的渐变效果。叶脉线条清晰，颜色较深，与叶子的整体颜色形成对比。整体来看，用笔细腻，敷色柔和，展现了传统中国画的特点。
