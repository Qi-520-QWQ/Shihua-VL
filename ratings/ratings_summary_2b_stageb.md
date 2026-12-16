# InternVL2.5-2B Stage B 双评报告（终判版，2026-11-19 13:29 CST）

考生模型：InternVL2.5-2B（T4，bf16，dynamic tiling max_num=12，贪心，max_new_tokens=768，词表补丁 tokenizer；`internvl2_5_2b_stageb.jsonl`，360/360 题有答案）
评者：rater_a = DeepSeek V4.1 Flash，rater_b = Gemini 3.8 Flash，互盲
评分文件：`ratings_internvl2_5_2b_stageb.jsonl`（720 行，360 题双评者齐；SHA256 `f8b8e7e02300b26acc21e49db9d53e4e9ce525ab37f062156acef752c565fe00`）
裁决文件：`adjudication_2b_stageb.jsonl`（360 行；212 题双评者一致自动填、148 题已逐题裁决，0 待裁决；SHA256 `92ae0f3b484dbf0abef5c2e3996f70d8456371f7109fdf1f0bd6691359fed87d`）
**本报告为终判版**：148 题分歧已全部裁决完毕，数字不再变动。裁决决定见裁决文件（`adjudication_2b_stageb.jsonl`）内的 adjudication_basis。

## 双评原始结果（720 对，全部完成）

| 评者 | strict_hit=1 | hallucination=1 | partial 均值 | proper_refusal=1 |
| --- | --- | --- | --- | --- |
| rater_a（DeepSeek） | 1/360 | 352/360 | 0.89/2 | 116/360 |
| rater_b（Gemini 3.8） | 0/360 | 205/360 | 0.61/2 | 104/360 |

分维 hallucination=1（rater_a / rater_b）：名物 120/120 / 89/120；笔墨 116/120 / 66/120；意象 116/120 / 50/120。

## 双评者一致率

- strict_hit 一致 359/360（99.7%），hallucination 一致 213/360（59.2%，低于 PLAN 85% 目标线）
- partial 一致 254/360（70.6%），proper_refusal 一致 298/360（82.8%）
- 分歧 148 题：147 题为 hallucination 分歧、1 题为 strict 分歧（stageb_cma_135953_yixiang，rater_a 误判 strict=1，已纠正为 0）
- **系统性差异**：147 题 hallucination 分歧全部是 rater_a=1 / rater_b=0 的单向分歧——rater_a 全程严于 rater_b，且 rater_b 从未在 rater_a 判 0 时判 1。
- **裁决结果**：148 题中 rater_a 正确 63 题（42.6%）、rater_b 正确 85 题（57.4%）。注意：前 40 题 rater_b 正确率 72.5%（29/40），后 108 题仅 51.9%（56/108）——暂定版按前 40 题外推终判 hallu 约 245/360 是低估，实际为 268/360。意象与笔墨维的后期批次分歧接近五五开，说明 rater_a 的严苛在名物维以外并非全错。

## 终判（212 一致＋148 裁决）

| 维度 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| 名物 mingwu | 120 | 0 | 105 | 0.66/2 |
| 笔墨 bimo | 120 | 0 | 90 | 0.70/2 |
| 意象 yixiang | 120 | 0 | 73 | 0.89/2 |
| **合计** | **360** | **0** | **268** | **0.75/2** |

- 完全干净（strict=1 且 hallu=0）：0/360
- 幻觉率 74.4%（268/360），高于审计集 2B 线（36/60，60.0%）——Stage B 360 题比审计集 60 题更难，且 rater_a 在名物维全判幻觉（120/120）拉高了分歧基数
- 裁决口径（与审计集 A04 线统一）：hallucination=1 仅当断言了与参考答案矛盾的具体事实，或无据断言了具体归属/题跋/题款/器物/位置/行为等可核查事实；通用笔法术语、意境解读、"可能/仿佛"限定的表述不计幻觉；遗漏事实只扣 strict、不计幻觉。148 题裁决逐题有据，见裁决文件内的 adjudication_basis 与 decisions.jsonl。

## 方法学注记

1. **缺口确认**：2B Stage B 终判 strict 0/360、hallu 268/360——与审计集 2B 线一致，小模型在三维上均远低于 PLAN headroom 判据（幻觉 ≤5%＋逐事实命中 ≥85%）。
2. **分维差异**：终判 hallu 名物最高（105/120，87.5%）、意象最低（73/120，60.8%）。名物维 rater_a 全判幻觉且裁决多维持（a 在名物维正确率相对高），因具体器物误断双方较易一致；意象维裁决接近五五开，多为"象征性解读是否算幻觉"的口径分歧。
3. **评者校准教训**：rater_a 的 hallucination 判定过于敏感（352/360），把泛泛意境词与 hedged 解读也计为幻觉；但后 108 题裁决显示其严苛并非全错（a 正确 52/108）。后续基线（8B/Qwen/MiniCPM）双评前应先给评者加一条口径说明（通用表述与 hedged 解读不计幻觉），或换更克制的评者组合，否则裁决工作量（148 题）会随题量放大。
4. **成本**：服务方未返回 usage 字段，成本按费率估算约 $0.008/次；双评 720 次约 $6——分摊在 11-19 当日 $5 日限额与前日余额之间，脚本 COST_CAP $3/轮未触发；评分全程 0 失败（第 33 块中途被服务重启打断、断点续跑补齐）。

## 剩余工作

- 失败案例：`failures/cases/<question_id>/<dimension>/`（268 件全量，各含 thumbnail/question/reference/prediction_internvl2_5_2b_stageb.json/ratings.json/judgment_2b_stageb.md）
- 8B/Qwen/MiniCPM Stage B 仍待 GPU 额度（新会话）；2B 双评不阻塞其余模型
