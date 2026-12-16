# 失败案例 stageb_cma_149391_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_149391（White-Robed Guanyin，White-Robed Guanyin (白衣觀音), late 1200s–early 1300s. Copy after Jueji Yongzhong (Chinese, active around 1300), Zhongfeng Mingben (Chinese, 1263–1323). Hanging sc）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物头部外侧的独立轮廓表现了什么形制？请指出这一细节在整幅画中的位置，并说明它可能关联的造像传统。

## 参考答案（锁定 v0）

人物头部外侧的独立圆形轮廓是头光（光轮），馆方称这一头光以金色细绘。它位于画幅中下部、上方题款之下，环绕白衣观音的头部。结合白衣观音的题材及圆轮环头的可见形态，它可能关联佛教菩萨造像中的头光传统。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中人物头部外侧的独立轮廓表现了佛像的“螺形”发髻，这是佛教艺术中常见的造型。这一细节位于人物头部下方，靠近画面中心。它可能关联的造像传统包括中国佛教中的螺髻佛像，这种发髻在古代佛像和雕塑中常见，象征智慧和慈悲。
