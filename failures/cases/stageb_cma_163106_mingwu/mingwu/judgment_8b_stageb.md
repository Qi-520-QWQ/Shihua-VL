# 失败案例 stageb_cma_163106_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_163106（Album of Daoist and Buddhist Themes: Procession of Daoist Deities: Leaf 1， (佛道主題畫冊): Album of Daoist and Buddhist Themes: Procession of Daoist Deities: Leaf 1, 1200s. China, Southern Song dynasty (1127-1279). Album; ink on paper; pain）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下方两侧人物手中的长柄器物是什么？请指出其具体位置，结合头部形状等可见细节，说明它们可能对应的器物形制或文化传统。

## 参考答案（锁定 v0）

画面左下与右下、主尊座台正前下方的两名卫士，各持一件近乎竖直的长柄兵器。器头向柄的一侧伸出，刃片轮廓弯曲、近似月牙，可能对应斧钺形长柄兵器，但馆方仅称其为兵器，未给出具体专名。两名卫士分列两侧的持械配置，可理解为道教神祇场景对人间帝王仪卫的参照。馆方两处说法不同：正文称三清之一，Did You Know 称紫微大帝，应保留这一差异。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画作中，画面下方两侧人物手中的长柄器物是长矛。

1. **位置**：
   - 左侧人物：位于画面下方左侧，手持长矛。
   - 右侧人物：位于画面下方右侧，手持长矛。

2. **细节**：
   - 长矛的矛头呈尖状，矛杆较长，符合古代长矛的特征。
   - 人物头部形状和服饰风格，显示出古代中国文化传统。

3. **形制与文化传统**：
   - 长矛是中国古代常见的兵器，常用于军队和狩猎。
   - 这种长矛形制在中国历史上广泛使用，尤其在战乱时期，是重要的武器之一。

综上所述，画面下方两侧人物手中的长柄器物是长矛，其形制和人物服饰都反映了中国古代的文化传统。
