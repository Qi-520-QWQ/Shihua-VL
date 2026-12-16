# 失败案例 stageb_cma_144920_mingwu（mingwu）——InternVL2.5-2B

- 作品：cma_144920（Zhi and Xu's Pure Conversation，Zhi and Xu's Pure Conversation (支許清言圖), 1643. Lan Ying (Chinese, 1585–after 1664). Hanging scroll; ink on paper; paintin）
- 考生模型：InternVL2.5-2B（T4，bf16，max_num=12，词表补丁 tokenizer）
- 终判：strict_hit=0，hallucination=1，partial 均值=0.50
- 双评者：rater_a strict=0/hallu=1；rater_b strict=0/hallu=1
- 裁决：双评者一致，无分歧

## 题干

画面下部两位人物的头部形貌与装束有何可辨认的差异？请说明具体是什么、各在何处，并指出这些细节可能关联的传统身份或服饰形制。

## 参考答案（锁定 v0）

两人位于画面下部、粗大松干左侧的岩台上：左侧稍下者头顶有深色的小冠或束髻状突起，穿宽大的长袍；右侧稍上、较靠近松干者头部圆净，似剃发，袍衣呈斜向披裹、衣褶交叠的样子。依据这种冠髻与似剃发的区别，左者可能对应馆方所述的道士许询，右者可能对应僧人支遁。人物很小，这些细节可作为僧道装束的形貌提示，但不足以辨定冠帽或袍服的具体制式。

## 2B 回答（全文见 prediction_internvl2_5_2b_stageb.json）

画面下部两位人物，一位跪地，一位半跪，均穿着传统服饰，但姿态和装束有明显区别。跪地人物穿着宽松的袍服，头戴冠帽，可能为官员或学者；半跪人物穿着较为正式的服装，头戴帽子，可能为僧侣或学者。这些细节可能关联传统身份或服饰形制，反映出他们可能分别代表官府与宗教或学术界。
