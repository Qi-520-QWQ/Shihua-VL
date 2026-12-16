# Qwen2.5-VL-7B-Instruct Stage B 双评报告（360 题全量终判版，2026-12-01 15:30 CST）

> **本版为 360 题全量终判版，取代 122 题版与 242 题版**：推理、双评、终判三项
> 全部完成（test 60＋val 60＋train 240）；本版数字即 Qwen-7B 线最终成绩，
> 可与 2B／8B 的 360 全量线直接并列排名。

考生模型：Qwen2.5-VL-7B-Instruct（T4 GPU，4bit，smart resize 256–1280，
max_new_tokens=768；`qwen2_5_vl_7b_stageb.jsonl` 360 行，SHA256
`f813834e641e…`；360 题全部有答案、0 error、0 空答；数据集
`data/stage_b/dataset_v0.jsonl` SHA256 `e80ae81c…`）
推理窗口：test/val 120 题＋train smoke 2 题于 2026-11-30 21:49–22:54
CST 落盘（T4 GPU，单题 13.0–96.5 秒，峰值显存 6.19–9.89GB）；
train 第一块 120 题于 2026-12-01 约 06:44–08:01（manifest
ts 08:00:58，3357.5 秒）；train 第二块 118 题于 2026-12-01 13:14–14:15:27
（cell 10 `--split train --start 120 --limit 120`，planned 118、
ok 118、failed 0，3421.5 秒；登录遇身份验证后切换账号继续——等价替代）；n_tiles 口径为 smart resize 后 28×28 patch 网格数
约 4896–5096，非 InternVL 切块数）
评者：rater_a = DeepSeek V4.1 Flash，rater_b = Gemini 3.8 Flash，互盲
评分文件：`ratings_qwen2_5_vl_7b_stageb.jsonl`（722 行，其中 scored 720 行、
score 为 null 的重试残留行 2——2026-11-30 23:39 stageb_cma_142641_bimo
rater_a 与 2026-12-01 00:46 stageb_met_40081_mingwu rater_a 的首试行，
各已于数分钟后重试成功覆盖，无害；360 对双评者齐；SHA256
`1a059f6c8535…`；manifest 2026-12-01 15:05:39：rated_questions 360，
both_raters 360，agree_strict_hit 359/360，agree_hallucination 234/360）
裁决文件：`adjudication_qwen7b_stageb.jsonl`（360 行；233 题双评者一致自动填、
127 题已逐题裁决，0 待裁决；SHA256 `1330db85e772…`；
应用前 50 行原始值均为 strict/hallu null、adjudicated false、correct_rater
null、adjudication_basis“待裁决”，凭 r3 decisions 文件可完整还原；
另有 r1/r2 备份 `.bak-122-20261201`、`.bak-242-20261201`、`.bak-242-20261201-r3`）
**本报告为 360 题全量终判版**：360 题的推理、双评、终判三项全部完成。
裁决决定见 `data/stage_b/adjudication_work/decisions_qwen7b_stageb.jsonl`
（37 行，r1）、`decisions_qwen7b_stageb_r2.jsonl`（40 行，r2）、
`decisions_qwen7b_stageb_r3.jsonl`（50 行，r3，SHA256 `1669c0eed99f…`）
以及裁决文件内的 adjudication_basis；分歧证据包 r3
`data/stage_b/adjudication_work/disagreements_qwen7b_stageb_r3.md`
（1333 行，SHA256 `d4aa6b78cbaf…`）；
裁决报告 `data/stage_b/adjudication_work/adjudication_qwen7b_stageb_r3_report.md`
（89 行，SHA256 `81df7d66970e…`，360 题整线终判版）；独立复核脚本
`data/stage_b/verify_adjudication_qwen7b_r3.py`（从评分文件＋三批 decisions
文件逐行重算 360 行 strict/hallu/partial 均值，0 不一致；242 子集复算与
上一版报告数值逐项相符）。

## 双评原始结果（360 对，全部完成）

| 评者 | strict_hit=1 | hallucination=1 | partial 均值 | proper_refusal=1 |
| --- | --- | --- | --- | --- |
| rater_a（DeepSeek） | 1/360 | 335/360 | 0.98/2 | 134/360 |
| rater_b（Gemini 3.8） | 0/360 | 209/360 | 0.78/2 | 121/360 |

分维 hallucination=1（rater_a / rater_b）：名物 112/120 / 82/120；
笔墨 111/120 / 66/120；意象 112/120 / 61/120。
分 split hallucination=1（rater_a / rater_b）：test 50/60 / 28/60；
val 52/60 / 38/60；train 233/240 / 143/240。

## 双评者一致率

- strict_hit 一致 359/360（99.7%），hallucination 一致 234/360（65.0%）
- partial 一致 286/360（79.4%），proper_refusal 一致 293/360（81.4%）
- 分歧 127 题（test 22／val 14／train 91；名物 30／笔墨 45／意象 52）：
  126 题 hallucination 分歧＋1 题 strict 分歧（137212_yixiang，甲 strict=1、
  乙 strict=0，hallu 均为 0，裁决 strict=0、乙正确）
- **系统性差异**：126 题 hallucination 分歧全部单向（rater_a=1／rater_b=0），
  0 题反向——与 2B／8B／MiniCPM 线单向模式一致，rater_a 全程严于 rater_b
- **裁决结果**：127 题中 rater_a 正确 74 题（58.3%）、rater_b 正确 53 题（41.7%）。
  判 hallu=1：74 题；判 hallu=0：53 题。甲的严苛约四成无据——与 MiniCPM 线
  （甲正确 29/144＝20.1%）相比，本线甲的误报相对较轻；但甲 hallu 335/360
  仍远高于终判 283/360，甲的幻觉判定仍不可单独采信，须经裁决

## 终判（360 题全量；233 一致＋127 裁决）

| 维度 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| 名物 mingwu | 120 | 0 | 104（86.7%） | 0.81/2 |
| 笔墨 bimo | 120 | 0 | 89（74.2%） | 0.85/2 |
| 意象 yixiang | 120 | 0 | 90（75.0%） | 0.99/2 |
| **合计** | **360** | **0** | **283（78.6%）** | **0.88/2** |

分 split：test 60 题 strict 0、hallu 37（61.7%）、partial 0.88/2；
val 60 题 strict 0、hallu 45（75.0%）、partial 0.80/2；
train 240 题 strict 0、hallu 201（83.8%）、partial 0.90/2。

分 split×分维 hallu：test 名物 14/20（70.0%）、笔墨 11/20（55.0%）、
意象 12/20（60.0%）；val 名物 14/20（70.0%）、笔墨 16/20（80.0%）、
意象 15/20（75.0%）；train 名物 76/80（95.0%）、笔墨 62/80（77.5%）、
意象 63/80（78.8%）。

- 完全干净（strict=1 且 hallu=0）：0/360
- 幻觉率 78.6%（283/360）
- 宽松命中（partial 均值 ≥1）：275/360（76.4%）
- 裁决口径（与 2B／8B／MiniCPM 线统一，见 `reports/validation/s0-4-deliberation-2026-11-20/RUBRIC_V1_FROZEN.md`）：hallucination=1 仅当断言了与参考答案矛盾的具体事实，或无据断言了具体归属/颜色/位置/器物/行为等可核查事实；通用笔法术语、意境解读、"可能/仿佛/似乎"限定的表述不计幻觉；遗漏事实只扣 strict、不计幻觉。127 题裁决逐题有据，见裁决文件内的 adjudication_basis、证据包与 decisions 文件；其中 74 题判甲正确（具体事实错安或直接矛盾，见裁决报告「第三批判 hallu=1 的 30 道分歧」清单及前两批清单），53 题判乙正确（试探性解读、通用印象词、通用文化象征联想、比较性概括或松散泛指词，不计幻觉）。

## 与 2B／8B／MiniCPM 线对照（口径相同，均为全量版）

| 模型 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| InternVL2.5-2B | 360 | 0 | 268（74.4%） | 0.75/2 |
| InternVL2.5-8B | 360 | 0 | 253（70.3%） | 0.84/2 |
| MiniCPM-V-2_6-int4 | 360 | 0 | 210（58.3%） | 0.82/2 |
| Qwen2.5-VL-7B-Instruct | 360 | 0 | 283（78.6%） | 0.88/2 |

- Qwen-7B 全量幻觉率（78.6%）低于 Qwen-3B（91.7%），高于 8B（70.3%）8.3pp、高于
  2B（74.4%）4.2pp；train 段是差距主要来源（Qwen-7B train 83.8% vs
  8B train 68.8%），test/val 段 Qwen-7B 反低于 8B（test 61.7% vs 68.3%、
  val 75.0% vs 78.3%）
- 分维形态：Qwen-7B 名物最高（86.7%）、意象 75.0%、笔墨 74.2%；8B 笔墨
  最高（78.3%）、名物 75.0%、意象最低（57.5%）；两线意象差距最大
  （＋17.5pp）
- 与 60 题审计集对照：Qwen-7B 60 题终判 strict 0/60、hallu 37/60（61.7%）、
  partial 0.78/2——Stage B 360 题版 78.6% 高于 60 题版 61.7%，test/val
  分集间亦有落差（test 61.7% vs val 75.0% vs train 83.8%）

## 方法学注记

1. **缺口确认**：Qwen-7B 全量 360 题 strict 0/360、hallu 283/360——与 2B／8B／
   MiniCPM 同档，远未达到 PLAN headroom 判据（幻觉 ≤5%＋逐事实命中 ≥85%）。
   train 名物 76/80（95.0%），与 2B val 名物 19/20（95.0%）并列全矩阵单格最高。
2. **评者校准教训再现**：rater_a hallu 335/360（93.1%）vs rater_b 209/360
   （58.1%），分歧 127 题中 126 题 hallu 分歧全部单向；裁决仅 74/127 判甲正确
   ——甲的严苛约四成无据。本线甲正确率（58.3%）高于 MiniCPM 线（20.1%）
   与 60 题 7B 线（1/19＝5.3%）——Stage B 题上甲的误报相对较轻，但仍不可单独
   采信。后续基线（Qwen-3B）双评前仍应给评者加口径说明（通用表述与
   hedged 解读不计幻觉），否则裁决工作量随题量放大。
3. **评分成本**：服务方未返回 usage 字段，成本不可精确计量；本轮 29 块完成
   720 对有效评分＋2 行旧失败残留，0 失败、0 次 429（2026-11-30 23:04–
   2026-12-01 15:05）。
4. **证据链**：评分脚本 `data/stage_b/rate_qwen2_5_vl_7b_stageb.py`
   （v1 冻结口径）；构建脚本 `data/stage_b/build_adjudication_qwen7b_stageb.py`
   （360 行，233 一致＋127 待裁决，待裁决行 strict/hallu 置 null）；
   应用脚本 r1/r2/r3（`data/stage_b/apply_adjudication_qwen7b_stageb*.py`，
   各只改当批分歧行，一致行与评分文件逐项核对无改动，rater 原始字段全未动）；
   独立复核脚本 `data/stage_b/verify_adjudication_qwen7b_r3.py`（0 不一致）。

## 剩余工作

- 360 矩阵余线：无。Qwen-3B 与 MiniCPM 均已于 2026-12-10 完成 360 全量终判，
  矩阵 5/5 已齐。
- Qwen-7B 线失败案例已于 2026-12-01 15:30 CST 同步入包 failures 目录（283 案全量）。
- R-C5 pilot：checkpoint-31 合并＋留出集评估待 T4 GPU 窗口与权重文件取回。
