# 失败案例 stageb_cma_137206_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_137206（Landscapes in Various Styles after Old Masters，Landscapes in Various Styles after Old Masters (倣古山水圖冊), 1690. Mei Qing (Chinese, 1623–1697). Album leaf: ink and color ）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下部树木附近的人工构筑物分别是什么？请指出具体位置，并依据可见细节说明其形制或关联的居住传统。

## 参考答案（锁定 v0）

画面下部偏左、两株高树右侧是低矮的坡顶屋舍，檐下可见竖直支撑。屋舍前方及右侧有栅栏状围护，以成排竖条围出屋前小院。这些细节可以说明屋舍与围院的形制，但不足以确认其属于某一特定地域或族群的居住传统。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画描绘了一处山水景观，画面下部树木附近的人工构筑物包括：

1. **左侧**：
   - 位置：树木左侧，靠近山脚。
   - 形制：看起来像是一个小型的亭子或凉亭。
   - 关联：这种建筑通常用于供人休憩，常见于园林或山水画中，以增添景观的雅致。

2. **中间**：
   - 位置：树木中间，靠近水边。
   - 形制：看起来像是一个小型的房屋或草堂。
   - 关联：这种建筑可能用于居住或避暑，常见于古代文人墨客的隐居之所。

3. **右侧**：
   - 位置：树木右侧，靠近山崖。
   - 形制：看起来像是一个小型的石屋或石洞。
   - 关联：这种建筑可能用于避暑或隐居，常见于古代文人墨客的隐居之所。

这些构筑物体现了古代中国文人墨客对自然景观的喜爱，以及他们追求隐逸生活的传统。
