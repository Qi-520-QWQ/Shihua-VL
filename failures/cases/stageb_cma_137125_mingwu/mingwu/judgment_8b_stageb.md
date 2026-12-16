# 失败案例 stageb_cma_137125_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137125（Xu Jingyang Moving His Family，Xu Jingyang Moving His Family (許旌陽移居圖), 1644. Cui Zizhong (Chinese, 1574–1644). Hanging scroll; ink and color on silk; overall: 268.2 x 66 cm (105 9/16 x 26 in.）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面中部人物的衣冠中，有哪些可辨认的物件或形制细节？请选择一项，说出它是什么、在画面何处，并据其外形指出可能对应的传统服饰形制。

## 参考答案（锁定 v0）

可选画面中部上层人物群中，许旌阳身上的红色衣服。其袖部轮廓较宽，衣身向下垂落，外形似传统宽袖长袍一类，但具体服饰名称尚不能确认。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

画面中部的人物中，有一位穿着红色衣冠的人物，其衣冠上有一个明显的圆形饰物。这个饰物位于人物的胸前，外形类似于“方心曲领”，即古代官员常穿的“补子”。这种饰物通常用于表示官阶和身份，常见于明朝官员的服饰中。
