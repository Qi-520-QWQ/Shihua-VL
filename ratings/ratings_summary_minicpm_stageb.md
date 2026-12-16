# MiniCPM-V-2_6-int4 Stage B 双评报告（360 题全量终判版，2026-12-10 15:xx CST）

> **本版为 360 题全量终判版，取代 351 题终判版**：9 道 error 题（train：
> met_36000／met_36095／met_40080 各 3 维）已于 2026-12-10 14:49–14:55 CST
> 在 T4 GPU 窗口重跑补齐，双评＋裁决全部完成。
> 351 题版数字已并入本版、不再单独引用；本版数字即全量结论，可与
> 2B／8B／Qwen-3B／Qwen-7B 的 360 全量线并列排名。

考生模型：MiniCPM-V-2_6-int4（T4 GPU，int4，dynamic tiling，
max_new_tokens=768，词表补丁 tokenizer；
`minicpm_v26_int4_stageb.jsonl` 369 行、360 唯一 id（前 360 行含 9 条 error 记录，
后 9 行为补跑新行，按 id 去重后全部有答案、0 error；SHA256
`b091e1585e361846b55fcec14e53d3883349e3731ebc2f980b5a34817ad0a50e`；
351 题旧版已备份 `.bak-351-20261210`；
新 9 题单题 12.7–30.6 秒，峰值显存 6.96–6.99GB，dataset_sha
`e80ae81c5da5`；test/val 120 题于 2026-11-23 前落盘，train 231 题于
2026-11-27 与 2026-11-29 补齐，末 9 题于 2026-12-10 14:49–14:55 落盘（T4 GPU 窗口）；推理 manifest 文件未随下载取回，
9 题数字以落盘行＋报告文本为准）
评者：rater_a = DeepSeek V4.1 Flash，rater_b = Gemini 3.8 Flash，互盲
评分文件：`ratings_minicpm_v26_int4_stageb.jsonl`（721 行，其中 scored 720 行、
失败行 1——2026-11-23 旧失败行 stageb_cma_149414_yixiang rater_a，
已有同对已评行覆盖，无害；360 对双评者齐；SHA256
`88357675409277419bf5ce3494e0a49c18f5a4cc98a24473e85c441ba63f6313`；
manifest 2026-12-10 15:07:06：rated_questions 360，both_raters 360，
agree_strict_hit 359/360，agree_hallucination 212/360）
裁决文件：`adjudication_minicpm_stageb.jsonl`（360 行；211 题双评者一致自动填、
149 题已逐题裁决，0 待裁决；SHA256
`8368c99aba74603ac2ec36e198b61949f6a8750cd9614141d08f97369419c0ad`；
前 351 行与备份 `.bak-351-20261210` 逐行一致，未变动）
**本报告为 360 题全量终判版**：360 题的推理、双评、终判三项全部完成。
裁决决定见 `data/stage_b/adjudication_work/decisions_minicpm_stageb.jsonl`
（test/val 52 行）、
`data/stage_b/adjudication_work/decisions_minicpm_stageb_train.jsonl`
（train 首批 36 行）与
`data/stage_b/adjudication_work/decisions_minicpm_stageb_train_r2.jsonl`
（train 第二批 56 行，SHA256
`c6ae9a620a8dd083ddc1c00242bf7ad84f7c40ba7bb40e97825a81917225287f`），
以及 `data/stage_b/adjudication_work/decisions_minicpm_stageb_r3.jsonl`
（9 题补齐轮 5 行），
以及裁决文件内的 adjudication_basis；分歧证据包
`data/stage_b/adjudication_work/disagreements_minicpm_stageb_train.md`
（train 36 节）与 `disagreements_minicpm_stageb_train_r2.md`
（train 56 节，2335 行）；r3 轮 5 题分歧裁决前已逐题读模型答案、
参考答案与三张原图。

## 双评原始结果（360 对，全部完成）

| 评者 | strict_hit=1 | hallucination=1 | partial 均值 | proper_refusal=1 |
| --- | --- | --- | --- | --- |
| rater_a（DeepSeek） | 1/360 | 328/360 | 0.917/2 | 126/360 |
| rater_b（Gemini 3.8） | 0/360 | 184/360 | 0.725/2 | 127/360 |

分维 hallucination=1（rater_a / rater_b）：名物 114/120 / 82/120；
笔墨 117/120 / 65/120；意象 97/120 / 37/120。
分 split hallucination=1（rater_a / rater_b）：train 210/240 / 118/240；
val 59/60 / 35/60；test 59/60 / 31/60。

## 双评者一致率

- strict_hit 一致 359/360（99.7%），hallucination 一致 212/360（58.9%）
- partial 一致 282/360（78.3%），proper_refusal 一致 287/360（79.7%）
- 分歧 149 题（train 97／test 28／val 24；名物 32／笔墨 52／意象 65）：
  hallucination 分歧 148 题、strict 分歧 1 题
  （stageb_cma_137212_yixiang，甲 strict=1／乙 strict=0，裁决乙正确：
  预测未说明瀑流位于画面中部、沿山壁下落，未命中全部必须事实）
- **系统性差异**：148 题 hallucination 分歧中 146 题是 rater_a=1 / rater_b=0
  的单向分歧，仅 2 题反向（stageb_cma_163125_yixiang、
  stageb_met_36149_yixiang，均为甲 hallu=0／乙 hallu=1，裁决两题均判甲正确：
  前者“似乎／可能”限定的仪式解读未断言禁断言；后者原图核实雾中山间中右部、
  屋舍上方确有三只飞鸟，预测“飞鸟”属实）——与 2B／8B 线单向模式一致，
  rater_a 全程严于 rater_b，且比 8B 线更极端（8B：115/118 单向，3 题反向）
- **裁决结果**：149 题中 rater_a 正确 30 题（20.1%）、rater_b 正确 119 题（79.9%）。
  判 hallu=1：28 题；判 hallu=0：121 题。rater_a 的严苛仅约五分之一有据，
  单向偏严的 146 题中有 116 题被裁决推翻——本线是五线中甲乙分歧最悬殊、
  乙的宽松最有据的一线（198 题版：甲正确 12/88；351 题版新增 56 题：
  甲正确 17、乙正确 39，判 hallu=1 15 题；360 题版新增 5 题：
  甲正确 1、乙正确 4，判 hallu=1 1 题）

## 终判（360 题全量；211 一致＋149 裁决）

| 维度 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| 名物 mingwu | 120 | 0 | 90（75.0%） | 0.696/2 |
| 笔墨 bimo | 120 | 0 | 73（60.8%） | 0.829/2 |
| 意象 yixiang | 120 | 0 | 47（39.2%） | 0.938/2 |
| **合计** | **360** | **0** | **210（58.3%）** | **0.821/2** |

分 split：train 240 题 strict 0、hallu 139（57.9%）、partial 0.827/2；
val 60 题 strict 0、hallu 37（61.7%）、partial 0.825/2；
test 60 题 strict 0、hallu 34（56.7%）、partial 0.792/2。

分 split×分维 hallu：train 名物 59/80（73.8%）、笔墨 45/80（56.3%）、
意象 35/80（43.8%）；val 名物 17/20（85.0%）、笔墨 13/20（65.0%）、
意象 7/20（35.0%）；test 名物 14/20（70.0%）、笔墨 15/20（75.0%）、
意象 5/20（25.0%）。

- 完全干净（strict=1 且 hallu=0）：0/360
- 宽松命中（partial 均值 ≥1）：256/360（71.1%）
- 幻觉率 58.3%（210/360）
- 裁决口径（与 2B／8B 线统一，见 `reports/validation/s0-4-deliberation-2026-11-20/RUBRIC_V1_FROZEN.md`）：hallucination=1 仅当断言了与参考答案矛盾的具体事实，或无据断言了具体归属/颜色/位置/器物/行为等可核查事实；通用笔法术语、意境解读、"可能/仿佛/似乎"限定的表述不计幻觉；遗漏事实只扣 strict、不计幻觉。149 题裁决逐题有据，见裁决文件内的 adjudication_basis、证据包与 decisions 文件；其中 9 题经原图目检核实（198 版 3 题：137204_bimo 与 137206_bimo 的"建筑"有据——同件 mingwu 参考答案已确认临水建筑／坡顶屋舍；137211_yixiang 的"稀疏枝叶"与"密集的枯秋树丛"直接相悖，原图为浓密深色树丛；351 版新增 1 题：36149_yixiang 的"飞鸟"属实，原图雾中山间确有三只飞鸟；360 版新增 5 题：36000_mingwu 的"翘角"无据——原图为单层临水亭榭、坡状屋顶，参考答案明言屋顶类型无法仅凭画面确认；其余 4 题判乙正确，均为宽松转述／印象词／通用文化常识，不触禁止断言）。

## 与 351 题版对照

- 351 题版（2026-11-29）：strict 0、hallu 206（58.7%）、partial 0.816/2
- 360 题版（本版）：strict 0、hallu 210（58.3%）、partial 0.821/2
- 新增 9 题：hallu 4（36000_yixiang、36095_mingwu、36095_yixiang 双评者一致；
  36000_mingwu 裁决甲正确）、partial 均值 1.00/2；前 351 行内容与备份
  `.bak-351-20261210` 逐行一致，未变动（extend 脚本只追加 9 行，
  apply 脚本只改 5 行分歧行）
- 口径注记：351 题版的 206 是按已答题计；360 题版的 210 为全量计，
  9 道 error 题已并入分子分母

## 与五线对照（口径相同，均为 360 题全量）

| 模型 | 题数 | strict_hit | hallucination | partial 均值 |
| --- | --- | --- | --- | --- |
| InternVL2.5-2B | 360 | 0 | 268（74.4%） | 0.75/2 |
| InternVL2.5-8B | 360 | 0 | 253（70.3%） | 0.84/2 |
| Qwen2.5-VL-3B | 360 | 0 | 330（91.7%） | 0.76/2 |
| Qwen2.5-VL-7B | 360 | 0 | 283（78.6%） | 0.88/2 |
| MiniCPM-V-2_6-int4 | 360 | 0 | **210（58.3%）** | **0.82/2** |

- MiniCPM 全量幻觉率（58.3%）为五线最低，比次低的 8B 线低 12.0pp；
  分维形态亦同：名物最高（75.0%）、意象最低（39.2%）；与 2B（名物最高、
  意象最低）同构，与 8B（笔墨最高）不同
- 与 60 题审计集对照：MiniCPM 60 题终判 strict 0/60、hallu 36/60（60.0%）、
  partial 0.80/2——Stage B 360 题版 58.3% 与之基本一致，缺口结论稳健；
  **全量结论已定：MiniCPM 是五线中幻觉率最低的一线**，但仍远未达到
  PLAN headroom 判据（幻觉 ≤5%＋逐事实命中 ≥85%），strict 仍为 0/360

## 方法学注记

1. **缺口确认**：MiniCPM 全量 360 题 strict 0/360、hallu 210/360——与 2B／8B
   同档，远未达到 PLAN headroom 判据（幻觉 ≤5%＋逐事实命中 ≥85%）。
2. **评者校准教训再现且加剧**：rater_a hallu 328/360（91.1%）vs rater_b
   184/360（51.1%），分歧 148 题中 146 题单向；裁决仅 30/149 判甲正确——
   甲的严苛约五分之四无据，是五线中偏严最甚的一线。后续基线双评前仍应
   给评者加口径说明（通用表述与 hedged 解读不计幻觉），否则裁决工作量
   随题量放大。
3. **评分成本**：服务方未返回 usage 字段，成本不可精确计量；三版累计 233 次调用，
   0 失败、0 次 429（198 版 152 任务、351 版 63 任务、360 版补 9 题 18 任务）。
4. **证据链**：评分脚本 `data/stage_b/rate_minicpm_v26_stageb.py`（v1 冻结口径）；
   构建脚本 `data/stage_b/build_adjudication_minicpm_stageb.py`＋
   `data/stage_b/extend_adjudication_minicpm_stageb.py`（仅追加 76 行 train，
   旧 122 行原样保留并逐行校验，备份 `.bak-122-20261127`）与
   `data/stage_b/extend_adjudication_minicpm_stageb_r2.py`（追加 153 行，
   旧 198 行原样保留并逐行校验，备份 `.bak-198-20261129`）与
   `data/stage_b/extend_adjudication_minicpm_stageb_r3.py`（追加 9 行，
   旧 351 行原样保留并逐行校验，备份 `.bak-351-20261210`）；
   应用脚本 `data/stage_b/apply_adjudication_minicpm_stageb_train.py`
   （只改 36 行分歧行）与
   `data/stage_b/apply_adjudication_minicpm_stageb_train_r2.py`
   （只改 56 行分歧行，前 198 行与备份逐行一致）与
   `data/stage_b/apply_adjudication_minicpm_stageb_r3.py`
   （只改 5 行分歧行，前 351 行与备份逐行一致）。
   失败案例归档 `data/stage_b/archive_failures_minicpm_stageb_r2.py`
   已更新为 360 全量版（210 案，`eval/failures/stageb_minicpm_index.md`）。
5. **9 题 error 口径注记**：9 题均为 train（met_36000／met_36095／met_40080
   各 3 维），2026-11-29 当日重下三张 Met 图与锁定 SHA 及字节数一致，
   上游未变，判为取图抖动；2026-12-10 已在 T4 GPU 窗口重跑补齐，
   9 题全部有答案、双评＋裁决完成，error 口径关闭。

## 剩余工作

- MiniCPM 线已全量终判（360/360），无剩余工作；360 矩阵 5/5 已齐。
- 360 矩阵余线（Qwen-3B、Qwen-7B）已于 2026-12-10 当日完成终判；
  矩阵计为 5/5，A100 触发集 1/6→2/6（第 1 项"360 矩阵补齐"已满足）。
- R-C5 2B/4B pilot 执行待 T4 GPU 窗口（训练包已齐；登录验证待完成，用户侧阻塞）。
