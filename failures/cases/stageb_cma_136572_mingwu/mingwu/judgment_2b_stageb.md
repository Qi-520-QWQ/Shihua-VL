# 失败案例 stageb_cma_136572_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_136572（Amitābha Triad，Amitābha Triad (阿彌陀三尊圖), possibly 1400s. China, Ming dynasty (1368–1644). Hanging scroll; ink and color on silk; painting: 95.3 x 50.2 cm (37 1/2 x 19 3/4 in.);）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=0
- 裁决：已裁决——rater_a正确：rater_a正确：“左侧人物位于右侧人物后方”为无据且错误的具体位置断言；仅泛称光环、未说明头光与杏仁形身光相套只扣strict。

## 题干

画中人物身后相套的圆形与尖顶形轮廓是什么？请指出其在画面中的具体位置，并说明这种组合可能指向何种造像传统或形制。

## 参考答案（锁定 v0）

这些轮廓是佛教造像的光背：画面中央阿弥陀佛头后有圆形头光，其外套着带条纹、向上收尖的杏仁形光背，环绕佛身。左右胁侍菩萨头后也各有圆光，中央相套的两层可理解为头光与身光组合的形制。此画曾被定为朝鲜早期李朝佛画；馆方认为包括条纹杏仁形光背在内的特征可能指向明初中国佛教绘画，并非确定归属。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画中人物身后相套的圆形与尖顶形轮廓是光环。左侧人物位于右侧人物后方，这种组合常见于佛教造像，特别是菩萨或佛的描绘，用以象征其神圣或超凡的地位。光环传统上指向佛或菩萨的圣洁与神性，常用于表示其开悟或解脱。
