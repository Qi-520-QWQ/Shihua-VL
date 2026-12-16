# InternVL2.5-8B Stage B 双评报告（360 题终判版，2026-11-26 06:55 CST）

> 本版取代 2026-11-22 的 test/val 终判版（119 题）。360 题全量终判已完成，
> test/val 数字见下文“与 test/val 版对照”一节，不再变动。

考生模型：InternVL2.5-8B（T4，int8，dynamic tiling，max_new_tokens=768，
词表补丁 tokenizer；`internvl2_5_8b_stageb.jsonl` 402 行；
351 题 max_num=12，末 9 题（8 道 train OOM＋149414_mingwu）以 --max-num 8 补跑，
峰值显存 9.85–11.68GB，均低于 tiles=13 时约 13.46GB 的 OOM 峰值）
评者：rater_a = DeepSeek V4.1 Flash，rater_b = Gemini 3.8 Flash，互盲
评分文件：`ratings_internvl2_5_8b_stageb.jsonl`（743 行，其中 scored 720 行、
失败行 23；360 对双评者齐；SHA256 `209a51d17ab3793f…`）
裁决文件：`adjudication_8b_stageb.jsonl`（360 行；241 题双评者一致自动填、
119 题已逐题裁决，0 待裁决；SHA256 `be4ecada109ab801…`）
**本报告为 360 题终判版**：推理、双评、终判三项全部完成。裁决决定见裁决文件（`adjudication_8b_stageb.jsonl`）内的 adjudication_basis。

## 双评原始结果（360 对，全部完成）

| 评者 | strict_hit=1 | hallucination=1 | partial 均值 | proper_refusal=1 |
| --- | --- | --- | --- | --- |
| rater_a（DeepSeek） | 2/360 | 324/360 | 0.94/2 | 125/360 |
| rater_b（Gemini 3.8） | 0/360 | 212/360 | 0.74/2 | 133/360 |

分维 hallucination=1（rater_a / rater_b）：名物 106/120 / 76/120；
笔墨 115/120 / 75/120；意象 103/120 / 61/120。
分 split hallucination=1（rater_a / rater_b）：train 217/240 / 140/240；
val 54/60 / 39/60；test 53/60 / 33/60。

## 双评者一致率

- strict_hit 一致 358/360（99.4%），hallucination 一致 242/360（67.2%）
- partial 一致 276/360（76.7%），proper_refusal 一致 292/360（81.1%）
- 分歧 119 题（train 83／val 15／test 20；名物 30／笔墨 40／意象 48）：
  hallucination 分歧 118 题、strict 分歧 2 题，其中 1 题
  （stageb_cma_137212_yixiang）两项均分歧
- **系统性差异**：118 题 hallucination 分歧中 115 题是 rater_a=1 / rater_b=0 的
  单向分歧，仅 3 题反向（rater_a=0 / rater_b=1）——与 2B 线单向模式一致，
  rater_a 全程严于 rater_b
- **裁决结果**：119 题中 rater_a 正确 43 题（36.1%）、rater_b 正确 76 题（63.9%）。
  判 hallu=1：44 题；判 hallu=0：75 题。rater_a 的严苛约三分之一有据，
  三分之二的单向偏严被裁决推翻——test/val 版“双评者各有约一半分歧判对”
  的结论在全量上不再成立：全量上 rater_b 的宽松多数有据。

## 终判（360 题全量；241 一致＋119 裁决）

| 维度 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| 名物 mingwu | 120 | 0 | 90 | 0.75/2 |
| 笔墨 bimo | 120 | 0 | 94 | 0.82/2 |
| 意象 yixiang | 120 | 0 | 69 | 0.95/2 |
| **合计** | **360** | **0** | **253** | **0.84/2** |

分 split：train 240 题 strict 0、hallu 165（68.8%）、partial 0.86/2；
val 60 题 strict 0、hallu 47（78.3%）、partial 0.73/2；
test 60 题 strict 0、hallu 41（68.3%）、partial 0.86/2。

- 完全干净（strict=1 且 hallu=0）：0/360
- 幻觉率 70.3%（253/360）
- 裁决口径（与 2B 线统一）：hallucination=1 仅当断言了与参考答案矛盾的具体事实，或无据断言了具体归属/颜色/位置/器物/行为等可核查事实；通用笔法术语、意境解读、"可能/仿佛/似乎"限定的表述不计幻觉；遗漏事实只扣 strict、不计幻觉。119 题裁决逐题有据，见裁决文件内的 adjudication_basis；其中多题经原图目检核实（如 49127 松树位置、36161 叶片浓淡）。

## 与 2B 线同口径对照（360 题全量）

| 模型 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| InternVL2.5-2B | 360 | 0 | 268（74.4%） | 0.75/2 |
| InternVL2.5-8B | 360 | 0 | 253（70.3%） | 0.84/2 |

- 8B 较 2B：幻觉率低 4.1 个百分点，partial 均值高 0.09/2，strict 同为 0——
  量级上仍是同一档，远未达到 PLAN headroom 判据（幻觉 ≤5%＋逐事实命中 ≥85%）
- 分维：8B 终判 hallu 笔墨最高（94/120，78.3%）、名物 90/120（75.0%）、
  意象最低（69/120，57.5%）；2B 为名物 105/120 最高、意象 73/120 最低——
  两线维间排序不同，笔墨是 8B 相对最弱的维

## 与 test/val 版对照

- test/val 版（2026-11-22，119 题）：strict 0、hallu 87（73.1%）、partial 0.79/2
- 全量版（本版，360 题）：strict 0、hallu 253（70.3%）、partial 0.84/2
- train 240 题加入后幻觉率从 73.1% 降至 70.3%，partial 从 0.79 升至 0.84；
  test/val 子集数字与 test/val 版一致，未变动

## 方法学注记

1. **缺口确认**：8B 全量终判 strict 0/360、hallu 253/360——8B 并未把 2B 的
   幻觉问题解决掉，只是从 74.4% 降到 70.3%。4.1 个百分点的差距不构成
   "8B 明显更强"的结论。
2. **评者校准教训再现**：rater_a hallu 324/360 vs rater_b 212/360，偏严程度与
   2B 线（352/360 vs 205/360）同构；但本次全量裁决显示甲的严苛仅约三分之一
   有据（43/119），乙的宽松约三分之二有据（76/119）——口径本身对"具体事实
   断言 vs 通用表述"的边界仍需逐题裁决兜底。后续基线（Qwen/MiniCPM）双评前
   仍应给评者加口径说明（通用表述与 hedged 解读不计幻觉），否则裁决工作量
   随题量放大。
3. **评分成本**：当日 $1 日限额内完成；末批 18 任务 0 次 429。
   服务方未返回 usage，成本不可精确计量。
4. **证据链**：评分与裁决均按 v1 冻结口径执行；119 题裁决逐题有据，见裁决文件内的 adjudication_basis（只改分歧行，一致行与 rater 原始评分逐行比对未动）。
5. **末 9 题口径注记**：8 道 train OOM 题与 149414_mingwu 以 --max-num 8
   （tiles≤9）补跑，其余 351 题为 max_num=12；切图数不同是末 9 题的已知
   口径差异，终判时未作加权。

## 剩余工作

- 360 矩阵余三线（Qwen-3B、MiniCPM、Qwen-7B）待推理＋双评＋终判；
  RUBRIC v2 阶段 0 闸门待冻结后余线评分才开评（PLAN v3）。
- R-C5 2B/4B pilot 执行待 GPU 窗口（训练包已齐）。
