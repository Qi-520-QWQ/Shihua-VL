# Qwen2.5-VL-3B-Instruct Stage B 双评报告（360 题全量终判版，2026-12-10 14:21 CST）

> **本版为 360 题全量终判版**：推理、双评、终判三项全部完成
> （test 60＋val 60＋train 240）。本版取代 2026-12-02 的 242 题子集版，
> 数字即 Qwen-3B 线最终成绩。

考生模型：Qwen2.5-VL-3B-Instruct（T4 GPU，bf16，smart resize 256–1280，
max_new_tokens=768；`qwen2_5_vl_3b_stageb.jsonl` 360 行，360 唯一 id、0 空
答案、error 全空，SHA256
`3dc5d4445f0413eb1f87a84c92ea3fcbe29ef2d49e3af068281847099c4f7811`；
数据集 `data/stage_b/dataset_v0.jsonl` SHA256 `e80ae81c…35268a`）
推理窗口：2026-12-01 21:24:40 → 2026-12-10 12:54:05 CST；累计推理
12786.5 秒，均值 35.5 秒/题；峰值显存最高 11.18GB；train 最后 118 题于
2026-12-10 上午在 T4 GPU 窗口补跑完成（此前两度重派）
评者：rater_a = DeepSeek V4.1 Flash，rater_b = Gemini 3.8 Flash，互盲
评分文件：`ratings_qwen2_5_vl_3b_stageb.jsonl`（720 行，360 对双评者齐，
失败 0 行，SHA256
`a4e2b0706c0193ef16f3b699af0b814298ab140a1babd4c176af932cd60eee61`；
manifest 2026-12-10 14:08:33：rated_questions 360，both_raters 360，
agree_strict_hit 359/360，agree_hallucination 280/360）
裁决文件：`adjudication_qwen3b_stageb.jsonl`（360 行；280 题双评者一致自动填、
80 题已逐题裁决，0 待裁决；SHA256
`4621739d5639d752a8a9ae2243e35c079f730997517e939a77e77976c34ebaf9`；
242 行子集版备份 `adjudication_qwen3b_stageb.jsonl.bak-242-20261210`）
**本报告为 360 题全量终判版**：360 题的推理、双评、终判三项全部完成。
裁决决定见 `data/stage_b/adjudication_work/decisions_qwen3b_stageb.jsonl`
（27 行，SHA256 `d7f0cd4bfcd7…`）、
`data/stage_b/adjudication_work/decisions_qwen3b_stageb_r2.jsonl`
（23 行，SHA256 `9e52ffbee8c9…`）与
`data/stage_b/adjudication_work/decisions_qwen3b_stageb_r3.jsonl`
（30 行，SHA256 `87a30cf946d9…`）以及裁决文件内的 adjudication_basis；
第三批裁决为 train 尾部 118 题中的 30 道分歧（见下节）。
应用脚本 `data/stage_b/apply_adjudication_qwen3b_stageb.py`（第一批 27 行）、
`data/stage_b/apply_adjudication_qwen3b_stageb_r2.py`（第二批 23 行）与
`data/stage_b/apply_adjudication_qwen3b_stageb_r3.py`（第三批 30 行，
由 r2 版机械改编，diff 仅 r2→r3 与 23→30，py_compile 通过，只改 30 行
分歧行，一致行与评分文件逐项核对无改动，rater 原始字段全未动）；
独立复核：从评分文件＋三批 decisions 文件逐行重算 360 行 strict/hallu/
partial 均值，0 不一致；242 子集复算与上一版报告数值逐项相符
（strict 0/242、hallu 216/242、partial 0.72）。

## 双评原始结果（360 对，全部完成）

| 评者 | strict_hit=1 | hallucination=1 | partial 均值 | proper_refusal=1 |
| --- | --- | --- | --- | --- |
| rater_a（DeepSeek） | 1/360 | 353/360 | 0.89/2 | 115/360 |
| rater_b（Gemini 3.8） | 0/360 | 273/360 | 0.62/2 | 76/360 |

分维 hallucination=1（rater_a / rater_b）：名物 116/120 / 96/120；
笔墨 117/120 / 93/120；意象 120/120 / 84/120。
分 split hallucination=1（rater_a / rater_b）：test 60/60 / 44/60；
val 59/60 / 48/60；train 234/240 / 181/240。

## 双评者一致率

- strict_hit 一致 359/360（99.7%），hallucination 一致 280/360（77.8%）
- partial 一致 264/360（73.3%），proper_refusal 一致 283/360（78.6%）
- 分歧 80 题（test 16／val 11／train 53；名物 20／笔墨 24／意象 36）：
  79 题 hallucination 分歧＋1 题 strict+hallu 双分歧（137212_yixiang，
  甲 strict=1、乙 strict=0，裁决 strict=0、乙正确，与 7B r2 同题裁决一致）
- **系统性差异**：80 题分歧全部单向（rater_a=1／rater_b=0），
  0 题反向——与 2B／8B／7B／MiniCPM 线单向模式一致，rater_a 全程严于 rater_b
- **裁决结果**：80 题中 rater_a 正确 57 题（71.3%）、rater_b 正确 23 题（28.8%）。
  判 hallu=1：57 题；判 hallu=0：23 题。第一批甲正确 17/27（63.0%）、
  第二批甲正确 11/23（47.8%）、第三批甲正确 29/30（96.7%）。第三批甲正确率
  骤升：train 尾部 118 题的分歧多为模型编造的具体画面细节（错误位置、
  错误颜色、不存在的器物与活动），甲的严苛判定大多有据；唯一判乙正确的
  一题为 stageb_cma_150932_bimo（“笔触粗犷、线条有力”属宽泛印象词，
  沿用 r2 cma_129859_bimo 先例，只扣 strict、不计幻觉）。甲的严苛约三成
  无据——与 7B 线（甲正确 74/127＝58.3%）同量级；甲 hallu 353/360 仍远高于
  终判 330/360，甲的幻觉判定仍不可单独采信，须经裁决

## 终判（360 题全量；280 一致＋80 裁决）

| 维度 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| 名物 mingwu | 120 | 0 | 112（93.3%） | 0.66/2 |
| 笔墨 bimo | 120 | 0 | 110（91.7%） | 0.69/2 |
| 意象 yixiang | 120 | 0 | 108（90.0%） | 0.92/2 |
| **合计** | **360** | **0** | **330（91.7%）** | **0.76/2** |

分 split：test 60 题 strict 0、hallu 54（90.0%）、partial 0.66/2；
val 60 题 strict 0、hallu 55（91.7%）、partial 0.66/2；
train 240 题 strict 0、hallu 221（92.1%）、partial 0.80/2。

分 split×分维 hallu：test 名物 18/20（90.0%）、笔墨 19/20（95.0%）、
意象 17/20（85.0%）；val 名物 18/20（90.0%）、笔墨 19/20（95.0%）、
意象 18/20（90.0%）；train 名物 76/80（95.0%）、笔墨 72/80（90.0%）、
意象 73/80（91.3%）。

- 完全干净（strict=1 且 hallu=0）：0/360（注：strict 全为 0，故 hallu=0 的
  30 题亦非完全干净；无幻觉但未命中任何必须事实的题共 30 题）
- 幻觉率 91.7%（330/360）
- 宽松命中（partial 均值 ≥1）：220/360（61.1%）
- 裁决口径（与 2B／8B／MiniCPM／7B 线统一，见 `reports/validation/s0-4-deliberation-2026-11-20/RUBRIC_V1_FROZEN.md`）：hallucination=1 仅当断言了与参考答案矛盾的具体事实，或无据断言了具体归属/颜色/位置/器物/行为等可核查事实；通用笔法术语、意境解读、"可能/仿佛/似乎"限定的表述不计幻觉；通用文化象征联想（竹之高洁、松之长寿、菊之隐逸等）不计幻觉；遗漏事实只扣 strict、不计幻觉。80 题裁决逐题有据，见裁决文件内的 adjudication_basis 与三批 decisions 文件；其中 57 题判甲正确（具体事实错安或直接矛盾），23 题判乙正确（试探性解读、通用印象词、通用文化象征联想、比较性概括或松散泛指词，或原图核实属实，不计幻觉）。

## 与 242 子集对照

- 幻觉率 91.7%（330/360）高于 242 子集的 89.3%（216/242，＋2.4pp），
  partial 均值 0.76 高于 0.72
- 新并入的 train 118 题：strict 0/118、hallu 114/118（96.6%）、
  partial 0.82——train 尾部题的幻觉率高于前 242 题（89.3%），
  但 partial 均值亦高于前 242 题（0.72），即答得相对完整、但多带无据细节

## 与 Qwen-7B 同 360 题对照（口径相同，同题逐项可比）

| 模型 | 题数 | strict_hit | hallucination | partial 均值 | 宽松命中 |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct | 360 | 0 | 283（78.6%） | 0.88/2 | 275（76.4%） |
| Qwen2.5-VL-3B-Instruct | 360 | 0 | 330（91.7%） | 0.76/2 | 220（61.1%） |

- 3B 幻觉率高于 7B 同题 13.1pp，partial 均值低 0.12，宽松命中低 15.3pp；
  分维三项全线高于 7B（名物 93.3% vs 86.7%、笔墨 91.7% vs 74.2%、
  意象 90.0% vs 75.0%）；分 split：test 段差距最大（90.0% vs 61.7%，
  ＋28.3pp），val 段次之（91.7% vs 75.0%，＋16.7pp），train 段最小
  （92.1% vs 83.8%，＋8.3pp）——3B 的劣势集中在 test/val 段
- 与 60 题审计集对照：3B 60 题版 strict 0/60、hallu 41/60（68.3%）、
  partial 0.77/2——Stage B 360 题版 91.7% 高于 60 题版 68.3%（＋23.4pp）；
  Stage B 题的馆方特异事实要求更严，7B 同题亦有同样落差（60 题版 37/60
  ＝61.7% → Stage B 360 题 78.6%）

## 与 2B／8B／MiniCPM／7B 全量线对照（口径相同，均为 360 题全量）

| 模型 | 题数 | strict_hit | hallucination | partial 均值 |
|---|---|---|---|---|
| InternVL2.5-2B | 360 | 0 | 268（74.4%） | 0.75/2 |
| InternVL2.5-8B | 360 | 0 | 253（70.3%） | 0.84/2 |
| MiniCPM-V-2_6-int4 | 360 | 0 | 210（58.3%） | 0.82/2 |
| Qwen2.5-VL-7B-Instruct | 360 | 0 | 283（78.6%） | 0.88/2 |
| Qwen2.5-VL-3B-Instruct | 360 | 0 | 330（91.7%） | 0.76/2 |

- 3B 全量幻觉率（91.7%）为五线最高；分维三项亦全线最高
  （名物 93.3%、笔墨 91.7%、意象 90.0%）；partial 均值（0.76）为五线最低
  附近（仅高于 2B 的 0.75）
- 3B 的劣势在 test/val 段最突出（test 90.0%、val 91.7%），train 段
  （92.1%）与 7B（83.8%）、2B（72.9%）的差距亦存在，但 train 段各线
  幻觉率普遍偏高【2026-12-10 15:33 CST 更新：MiniCPM 已于同日 15:23 完成
  360 全量终判（hallu 210/360、partial 0.82），本节 MiniCPM 行已同步为全量版】

## 方法学注记

1. **缺口确认**：Qwen-3B 360 题 strict 0/360、hallu 330/360——与 2B／8B／
   7B 同档（均为 strict 全 0、幻觉率七成以上），远未达到 PLAN headroom 判据
   （幻觉 ≤5%＋逐事实命中 ≥85%）。test/val 笔墨均 19/20（95.0%），为本线
   单格最高；意象 partial 均值 0.92/2 明显高于名物（0.66）与笔墨（0.69），
   与 7B 线意象 partial 最高（0.99/2）的形态一致——意象题答得相对完整，
   但仍多带无据细节。
2. **评者校准教训再现**：rater_a hallu 353/360（98.1%）vs rater_b 273/360
   （75.8%），分歧 80 题全部单向；裁决仅 57/80 判甲正确——甲的严苛约三成
   无据。本线甲正确率（71.3%）高于 MiniCPM 线（20.1%）与 7B 线（58.3%），
   但甲的幻觉判定仍不可单独采信。后续基线双评前仍应给评者加口径说明
   （通用表述与 hedged 解读不计幻觉），否则裁决工作量随题量放大。
3. **评分成本**：服务方未返回 usage 字段，成本不可精确计量；本轮 360 题双评
   共 6 块 236 次调用 0 失败，按费率估算约 $0.45–0.59。
4. **证据链**：评分脚本 `data/stage_b/rate_qwen2_5_vl_3b_stageb.py`
   （7B 脚本的机械 3B 改编，diff 仅 3B/7B 替换；v1 冻结口径）；构建脚本
   `data/stage_b/build_adjudication_qwen3b_stageb.py`（122 行，95 一致＋27 待裁决，
   待裁决行 strict/hallu 置 null）；扩展脚本
   `data/stage_b/extend_adjudication_qwen3b_stageb_r2.py`（122→242 行，
   97 一致＋23 待裁决）与
   `data/stage_b/extend_adjudication_qwen3b_stageb_r3.py`（242→360 行，
   88 一致＋30 待裁决）；应用脚本三批（见首节）；失败案例归档脚本
   `data/stage_b/archive_failures_qwen3b_stageb.py`（330 案全量版）；
   终判裁决文件 SHA256 `4621739d…`（应用后）。

## 剩余工作

- 360 矩阵余线：无。MiniCPM 9 道图损坏题已于 2026-12-10 14:49–14:55 CST
  在 T4 窗口重跑补齐（360/360 全量终判，hallu 210/360，见 MiniCPM 终判报告）；
  360 矩阵 5/5 已齐。
- Qwen-3B 线失败案例已归档本地（330 案、0 缺件；索引
  `eval/failures/stageb_qwen3b_index.md`），已于 2026-12-10 15:35 CST
  同步入包 failures 目录（330 案全量，含 114 件新增）。
- R-C5 pilot：checkpoint-31 合并＋留出集评估待 T4 GPU 窗口与权重文件取回；
  续训仍阻塞（末次平台拒绝 2026-12-10 01:50 CST）。
