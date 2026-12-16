# 失败案例 stageb_cma_148395_mingwu（mingwu）——InternVL2.5-8B

- 作品：cma_148395（In the Palace，In the Palace (宮中圖), before 1140. After a work attributed to Zhou Wenju (Chinese, active 942–961). Handscroll; ink and l）
- 考生模型：InternVL2.5-8B（T4 GPU，int8-8bit，词表补丁 tokenizer；max_num 见 prediction_internvl2_5_8b_stageb.json，8 道 OOM 题与 149414_mingwu 为 max_num=8，其余为 12）
- 终判：strict_hit=0，hallucination=1，partial 均值=1.00
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画中人物头部的深色造型可辨认为何种发式或头饰？请指出对应人物的位置，并依据可见轮廓说明其关联的传统装束形制。

## 参考答案（锁定 v0）

人物画段中部的几位成年女子，以及右部案几附近的女子，头顶深色造型可辨为盘束隆起的发髻，可概称为高髻。其可见轮廓在头顶向上隆起、聚成团块，但不宜进一步指定某种专名髻式或冠帽。这些繁复发式与流动的长袍相配，按馆方描述令人联想到唐代风尚。

## 8B 回答（全文见 prediction_internvl2_5_8b_stageb.json）

这幅画是《唐宫仕女图》，画中人物头部的深色造型可辨认为高髻。高髻是唐代妇女常见的发式，通常将头发高高盘起，并用簪子固定。

对应人物的位置：
- 图中左侧人物和中间人物的发髻较为明显。
- 右侧人物的发髻也较为明显。

关联的传统装束形制：
- 高髻通常与唐代妇女的华丽服饰相搭配，如宽袖长裙，衣襟上常饰有花纹或刺绣。
- 这些人物可能还佩戴有发簪、发钗等头饰，以增加整体造型的华丽感。

不确定性说明：
- 由于画作年代久远，部分细节可能因时间流逝而模糊不清。
- 不同人物的头饰细节可能存在差异，但总体上仍可辨认为高髻。
