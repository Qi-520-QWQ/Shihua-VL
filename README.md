# Shihua-VL —— 公开评测包

Shihua-VL 从名物考据、笔墨技法、诗画意象三个维度评测模型对中国古画细节的理解。
主评测集有 120 件作品、360 题，开发层有 20 件作品、60 题。每题带锁定参考答案、必需事实、禁止断言与证据出处。
两层分别报告结果，不混合计算平均值。

> **v1.0（2026-12-16）已发布。** 360 题基线矩阵已完成 5/5 线。补丁版已在 T4 GPU 上通过复验，取图 120/120，两题 Smoke 均成功。评测结论见 `docs/decision.md`。

## 目录

| 路径 | 内容 |
| --- | --- |
| `data/questions.jsonl` | 60 题：题干、锁定参考答案、必需事实、可接受别名、禁止断言、证据出处、answerability（60 行） |
| `data/dataset_v0.jsonl` | 360 题主评测集：120 件 × 3 维（train 80／val 20／test 20 件；朝代各 30 件；题材 山水 48／人物 36／花鸟 36），锁定 v1.0，禁用於训练（360 行） |
| `data/image_pixel_sha256.json` | 主评测集 120 张锁定图的尺寸与解码像素 SHA-256，供文件校验不符时复核 |
| `data/items.jsonl` | 20 件作品：馆藏出处、授权证据、原图 URL＋SHA256（20 行） |
| `data/museum_descriptions.md` | 20 馆方页实取描述 |
| `data/visual_notes.md` | 20 图原图目检笔记 |
| `data/SCREENING_RULES.md` | 选图八条硬规矩 |
| `predictions/reference_gemini4carbon.jsonl` | 旗舰参照 Gemini 4 Carbon 60 题原始答案（60 行） |
| `predictions/reference_gemini4argon.jsonl` | 首选参照 Gemini 4 Argon · High gemini-4-argon-high，**60/60 全齐** |
| `predictions/internvl2_5_2b.jsonl` | InternVL2.5-2B（T4，bf16，max_num=12）原始答案，见下方去重规则 |
| `predictions/internvl2_5_8b.jsonl` | InternVL2.5-8B（T4，int8-8bit，max_num=12）原始答案（60 行） |
| `predictions/internvl2_5_4b.jsonl` | InternVL2.5-4B（T4，bf16，max_num=12）原始答案（60 行） |
| `predictions/qwen2_5_vl_7b.jsonl` | Qwen2.5-VL-7B（T4，4bit，smart resize 256–1280）原始答案（60 行） |
| `predictions/qwen2_5_vl_3b.jsonl` | Qwen2.5-VL-3B（T4，bf16，smart resize 256–1280）原始答案（60 行） |
| `predictions/minicpm_v26_int4.jsonl` | MiniCPM-V-2_6-int4（T4，int4，max_slice_nums=9）原始答案（60 行） |
| `predictions/reference_gemini38flash.jsonl` | Gemini 3.8 Flash 无元数据基线 60 题原始答案（60 行） |
| `predictions/reference_gemini38flash_metadata.jsonl` | Gemini 3.8 Flash 有元数据条件 60 题原始答案（60 行） |
| `predictions/*_manifest.json` | 各预测文件的运行清单 |
| `ratings/ratings_reference_gemini4carbon.jsonl` | Carbon 双评原始评分记录（含重试记录，见下方说明） |
| `ratings/ratings_internvl2_5_2b.jsonl` | 2B 双评原始评分记录（含重试记录） |
| `ratings/ratings_internvl2_5_8b.jsonl` | 8B 双评原始评分记录（120 行，零失败重试） |
| `ratings/ratings_internvl2_5_4b.jsonl` | 4B 双评原始评分记录（143 行，含 23 行容量窗失败重试记录） |
| `ratings/ratings_qwen2_5_vl_7b.jsonl` | Qwen2.5-VL-7B 双评原始评分记录（120 行，零失败重试） |
| `ratings/ratings_qwen2_5_vl_3b.jsonl` | Qwen2.5-VL-3B 双评原始评分记录（120 行，零失败重试） |
| `ratings/ratings_minicpm_v26.jsonl` | MiniCPM-V-2_6-int4 双评原始评分记录（120 行，零失败重试） |
| `ratings/ratings_reference_38flash.jsonl` | 3.8 Flash 无元数据基线双评原始评分记录（122 行，含 2 行容量窗失败重试记录） |
| `ratings/ratings_reference_38flash_metadata.jsonl` | 3.8 Flash 有元数据条件双评原始评分记录（124 行，含 4 行容量窗失败重试记录） |
| `ratings/adjudication_carbon.jsonl` | Carbon 裁决后终判，**60 行，为准** |
| `ratings/adjudication_2b.jsonl` | 2B 裁决后终判，**60 行，为准** |
| `ratings/adjudication_8b.jsonl` | 8B 裁决后终判，**60 行，为准** |
| `ratings/adjudication_4b.jsonl` | 4B 裁决后终判，**60 行，为准** |
| `ratings/adjudication_qwen2_5_vl_7b.jsonl` | Qwen2.5-VL-7B 裁决后终判，**60 行，为准** |
| `ratings/adjudication_qwen2_5_vl_3b.jsonl` | Qwen2.5-VL-3B 裁决后终判，**60 行，为准** |
| `ratings/adjudication_minicpm_v26.jsonl` | MiniCPM-V-2_6-int4 裁决后终判，**60 行，为准** |
| `ratings/adjudication_38flash.jsonl` | 3.8 Flash 无元数据基线裁决后终判，**60 行，为准** |
| `ratings/adjudication_38flash_metadata.jsonl` | 3.8 Flash 有元数据条件裁决后终判，**60 行，为准** |
| `ratings/ratings_summary_*.md` | 十线评分汇总 |
| `failures/cases/` | 1404 件失败案例。开发层 60 件，主评测集按模型计 2B 268 件、8B 253 件、MiniCPM 210 件、Qwen-7B 283 件、Qwen-3B 330 件。同题共用目录，共 415 个题目目录，含缩略图、题干、参考答案、模型预测、双评和裁决书。 |
| `docs/decision.md` | 验证期结论（定稿 v1：继续） |
| `docs/scoring_tiers_analysis.md` | strict 口径分层计分分析（2026-11-16） |
| `docs/a04-2b-spotcheck-2026-11-15.md` | 2B 单评抽查 15 题 |
| `docs/a04-reference-channel.md` | 参照通道核查与定案 |
| `docs/reference_rerate_results.md` | Gemini 4 Argon · High 第三方复核结果（Claude Sonnet 5.5 High 盲评 10 题） |
| `docs/landscape.md` | 查重报告（未发现等价项目） |
| `docs/README_A04_T4.md` | T4 审计运行协议 |
| `docs/reference_batches3-4_prompts.md` | Gemini 4 Argon · High 参照答案转录说明 |
| `scripts/` | 可运行脚本：参照跑、双评、T4 审计、词表补丁、Gemini 4 Argon · High 转录 |
| `notebooks/reproduce_2b_baseline.ipynb` | 可选便利：2B 基线一键复现（2B-only） |
| `notebooks/reproduce_2b_baseline_stageb.ipynb` | 可选便利：2B 基线一键复现（360 题主评测集，2B-only） |
| `ENVIRONMENT.md` | 开发层复现配置。两份 notebook 的 protobuf 版本要求见下方复现说明。 |
| `CHANGELOG.md` | 版本变更记录 |
| `CONTRIBUTING.md` | 提交模型结果（PR）与真值勘误（Issue）通道、题目 ID 稳定承诺 |
| `.github/ISSUE_TEMPLATE/` | Issue 模板：真值勘误、提交模型结果 |
| `MANIFEST.json` | 7204 个文件的 SHA-256 清单，不含清单本身 |

## 结果（裁决后，60 题）

| 线 | strict_hit | hallucination | partial 均值（0–2） | 完全干净 |
| --- | --- | --- | --- | --- |
| Gemini 4 Carbon（旗舰参照） | 4/60（6.7%） | 41/60（68.3%） | 1.34 | 3/60 |
| Gemini 4 Argon · High（首选参照） | 2/60（3.3%） | 45/60（75.0%） | 1.18 | 2/60 |
| InternVL2.5-2B（T4 本地） | 0/60（0%） | 36/60（60.0%） | 0.58 | 0/60 |
| InternVL2.5-8B（T4 本地，int8-8bit） | 0/60（0%） | 35/60（58.3%） | 0.79 | 0/60 |
| InternVL2.5-4B（T4 本地） | 0/60（0%） | 36/60（60.0%） | 0.82 | 0/60 |
| Qwen2.5-VL-7B（T4 本地，4bit） | 0/60（0%） | 37/60（61.7%） | 0.78 | 0/60 |
| Qwen2.5-VL-3B（T4 本地，bf16） | 0/60（0%） | 41/60（68.3%） | 0.77 | 0/60 |
| MiniCPM-V-2_6-int4（T4 本地，int4） | 0/60（0%） | 36/60（60.0%） | 0.80 | 0/60 |
| Gemini 3.8 Flash（无元数据，对照基线） | 4/60（6.7%） | 53/60（88.3%） | 1.25 | 1/60 |
| Gemini 3.8 Flash（有元数据，对照） | 14/60（23.3%） | 55/60（91.7%） | 1.65 | 4/60 |

元数据对照为同模型配对实验（非基线矩阵线）：有元数据使 strict 4→14、partial 均值 1.25→1.65，但幻觉率 53→55 未降——元数据使答案更全更准，不治幻觉。

分维 strict：Carbon 名物 1/20、笔墨 2/20、意象 1/20；2B 三维全 0/20；8B 三维全 0/20；4B 三维全 0/20；Qwen 三维全 0/20；Qwen-3B 三维全 0/20；MiniCPM 三维全 0/20；3.8 Flash 无元数据 名物 2/20、笔墨 1/20、意象 1/20，有元数据 名物 4/20、笔墨 2/20、意象 8/20。
8B 幻觉分维 名物 16/20、笔墨 15/20、意象 4/20（意象为四线最低）；8B 宽松命中（partial 均值 ≥1）39/60（65.0%），高于 2B 的 28/60——8B 增益在「答多答全」不在「答对考据事实」。4B 幻觉分维 名物 18/20、笔墨 13/20、意象 5/20；4B 宽松命中 41/60（68.3%），略高于 8B 的 39/60——同样是答案更全而非考据更准。Qwen 幻觉分维 名物 13/20、笔墨 14/20、意象 10/20；Qwen 宽松命中 39/60（65.0%），与 8B 持平——不同厂商、不同架构的 7B 级模型落在同一分数带，缺口是任务本身的考据难度、非某一模型家族的短板。Qwen-3B 幻觉分维 名物 18/20、笔墨 13/20、意象 10/20；Qwen-3B 宽松命中 38/60（63.3%）——3B 的答案完整度与 7B 同档，但幻觉为小模型线最高（41/60，与 Carbon 旗舰线持平），且更易编造具体的画面细节（见 `docs/decision.md` 方法学事项 2 与 7）。MiniCPM 幻觉分维 名物 16/20、笔墨 15/20、意象 5/20；MiniCPM 宽松命中 37/60（61.7%）——首个非 InternVL/Qwen 架构的小模型基线（中文厂商 VLM 一款），与同级模型落在同一分数带（见 `docs/decision.md` 方法学事项 2 与 8）。3.8 Flash 幻觉分维：无元数据 名物 20/20、笔墨 18/20、意象 15/20，有元数据 名物 20/20、笔墨 19/20、意象 16/20；宽松命中无元数据 53/60、有元数据 59/60——元数据对照结论见 `docs/decision.md` 方法学事项 5。
详见 `docs/decision.md` 与 `docs/scoring_tiers_analysis.md`（strict 口径严苛性分析：
Carbon 宽松命中 partial ≥ 1 达 55/60，strict 只计全中；幻觉率在任何口径下都远超 5% 门槛，
「缺口确认」结论不依赖 strict 口径）。

## 去重与读取规则（重要）

- `predictions/internvl2_5_2b.jsonl` 共 64 行、60 个唯一 id：4 个重复 id
  （met_39936 三题、met_40062 mingwu）各有一条早期失败记录（空答案＋error 字段，
  tokenizer 故障期）与一条后期成功记录（带 `tokenizer_source` 字段）。
  **读取时以后来的成功记录为准**，失败记录留档仅供追溯。
- `predictions/internvl2_5_8b_stageb.jsonl` 共 402 行、360 个唯一 id：29 条为 OOM 失败记录（空答案＋error 字段），373 条成功记录中有 13 个 id 出现两次（重跑成功记录）。**读取时以同 id 的最后一条成功记录为准**，失败记录与早期成功记录留档仅供追溯。`ratings/ratings_internvl2_5_8b_stageb.jsonl` 743 行含 23 行失败重试记录，逐题终判以 `ratings/adjudication_8b_stageb.jsonl`（360 行）为准。
- `predictions/minicpm_v26_int4_stageb.jsonl` 共 369 行、360 个唯一 id（360 题全量版；前 360 行含 9 条 error 记录、后 9 行为补跑新行，按 id 去重后 360 题全部有答案）：9 条 error 记录（已由补跑行覆盖）。`ratings/ratings_minicpm_v26_int4_stageb.jsonl` 721 行含 1 行 11-23 旧失败记录（stageb_cma_149414_yixiang 甲，done=false、无 score，已有同对已评行覆盖），逐题终判以 `ratings/adjudication_minicpm_stageb.jsonl`（360 行）为准。
- `predictions/qwen2_5_vl_7b_stageb.jsonl` 共 360 行、360 个唯一 id（全量版；test 60＋val 60＋train 240）：0 error、0 空答。`ratings/ratings_qwen2_5_vl_7b_stageb.jsonl` 722 行含 2 行旧失败残留行（stageb_cma_142641_bimo 与 stageb_met_40081_mingwu 的 rater_a 首试行，score=null，已有同对已评行覆盖），逐题终判以 `ratings/adjudication_qwen7b_stageb.jsonl`（360 行）为准。
- `predictions/qwen2_5_vl_3b_stageb.jsonl` 共 360 行、360 个唯一 id（360 题全量版；test 60＋val 60＋train 240）：0 error、0 空答。`ratings/ratings_qwen2_5_vl_3b_stageb.jsonl` 720 行（360 对双评者齐，0 失败），逐题终判以 `ratings/adjudication_qwen3b_stageb.jsonl`（360 行）为准。
- `ratings/ratings_*.jsonl` 行数多于 120（Carbon 155 行、2B 129 行；8B 恰 120 行，零失败重试）：
  含网关 503 等失败重试记录。**逐题终判以 `ratings/adjudication_*.jsonl`（各 60 行）为准**，
  原始 ratings 文件仅供审计追溯。
- 3 条参考答案标注 `verified_evidence_insufficient`
  （met_51705 bimo/yixiang、cma_141693 mingwu）：答案中已明写无法确认之项，不编造。

## 图像获取

原图不随包分发。开发层 20 张图约 54 MB，按 `data/items.jsonl` 中的 `source.image_url` 下载，核对 `source.sha256`。
主评测集 120 张图由 Stage B 脚本按 `data/dataset_v0.jsonl` 取回，校验方法见下节。逐件授权证据见 `source.rights_statement` 与 `source.rights_evidence`，缩略图见 `failures/cases/`。

## 复现

两份 2B notebook 均要求 `transformers==4.49.0` 和 `protobuf>=7.37.0`。实测 sentencepiece 0.2.3 与 protobuf 6.33.6 组合会触发 pb2 报错。升级 protobuf 后请重启运行时，从首个代码单元重新执行。

- **开发层 60 题**按 `ENVIRONMENT.md` 的步骤运行，或使用 `notebooks/reproduce_2b_baseline.ipynb`。输出为 `predictions/internvl2_5_2b_reproduced.jsonl`。
- **主评测集 360 题**使用 `notebooks/reproduce_2b_baseline_stageb.ipynb`。确认数据集校验通过、词表补丁打印 `VALIDATED` 后，运行取图单元（cell 6）。120 张图全部通过后先跑两题 Smoke，再按 test、val、train 前半、train 后半分块运行。输出为 `predictions/internvl2_5_2b_stageb_reproduced.jsonl`，与包内基线预测分开保存。
- **Stage B 双通道取图校验**由 `scripts/run_audit_stageb.py` 和 cell 6 执行。先比对文件 SHA-256 与 `image.derived_sha256`。若不符，再比对解码像素 SHA-256 与 `data/image_pixel_sha256.json` 中该作品的记录。任一匹配即接受，两者均不符即拒绝。像素哈希输入为 `宽x高 RGB\n`（宽高用十进制，末尾为换行）后接 Pillow `convert('RGB')` 的行优先字节。锁定的 `derived_sha256` 保持原值。

**S4 复现实测（补丁前）** 2B 在 T4 上尝试 360 题，ok 348、失败 12（test 60/60、val 57/60、train 231/240）。成功的 348 题中，266 题与基线答案逐字相同，82 题有差异。12 次失败均由馆方重编码的 4 张 Met 图触发文件 SHA-256 门禁，每图涉及 3 题。`met_36000`、`met_36047`、`met_36095`、`met_40080` 的解码像素与锁定图逐点相同。

**S4 补丁后复验（2026-12-16）** 在本地重新下载的 4 张 Met 图均通过像素校验。在 T4 GPU 环境中联网取图 120/120，116 张通过文件校验，上述 4 张通过像素校验。两题 Smoke 均成功，未重跑 360 题。

### 其他运行与评分脚本

- 参照跑：`scripts/run_reference_carbon.py`（Gemini 4 Carbon，reasoning none，stream＋逐题落盘；注意单次 completion 硬顶 16,384 token）。服务地址与密钥文件由环境变量 `SHIHUA_API_BASE_URL` / `SHIHUA_API_KEY_FILE` 配置。
- 双评：`scripts/rate_reference_carbon.py`、`scripts/rate_internvl2b.py`（DeepSeek V4.1 Flash＋Gemini 3.8 Flash 互盲，模型身份隐藏）。
- T4 审计：`scripts/run_audit_t4.py`＋`docs/README_A04_T4.md`（transformers==4.49.0 钉版＋词表补丁 `scripts/patch_tokenizer_null.py`，见 README 内故障史）。
- 8B 线：int8-8bit 于 2026-11-18 01:00 CST 跑完 60/60（早期 NF4 路径因加载错误退役，改用 int8）；双评 120/120 对＋8 题裁决已完成（终判 strict 0/60、hallu 35/60，见 `ratings/ratings_summary_8b.md`）。

## 许可

代码采用 MIT，标注与评测数据采用 CC-BY-4.0，见 `LICENSES.md`。主评测集图像按馆方逐件声明使用，CMA 98 件为 CC0，Met 22 件为公共领域，详见 `docs/dataset_v0_lock_report.md`。

## v1.0 主评测集结果（360 题）

**S2 基线覆盖为 60 题层 ≥6 线、360 集 5/5 线。** 4B 只参加开发层评测，主评测集共五条全量线。

主评测集 360 题已锁定（`data/dataset_v0.jsonl`，v1.0，禁用於训练；锁定报告见 `docs/dataset_v0_lock_report.md`）；
60 题审计集转为开发层（dev），两层分层报告、不混平均。360 题基线矩阵（5 个可复现基线跑全集）：InternVL2.5-2B 已完成 360 题（strict 0/360、幻觉 268/360，见 `predictions/internvl2_5_2b_stageb.jsonl` 与 `ratings/ratings_summary_2b_stageb.md`）；InternVL2.5-8B 已完成 360 题（strict 0/360、幻觉 253/360，见 `predictions/internvl2_5_8b_stageb.jsonl` 与 `ratings/ratings_summary_8b_stageb.md`）；MiniCPM-V-2_6-int4 已完成 360 题（终判 strict 0/360、幻觉 210/360，见 `predictions/minicpm_v26_int4_stageb.jsonl` 与 `ratings/ratings_summary_minicpm_stageb.md`）；Qwen2.5-VL-7B 已完成 360 题（test/val 各 60/60＋train 240，终判 strict 0/360、幻觉 283/360，见 `predictions/qwen2_5_vl_7b_stageb.jsonl` 与 `ratings/ratings_summary_qwen7b_stageb.md`）；Qwen2.5-VL-3B 已完成 360 题（test/val 各 60/60＋train 240，终判 strict 0/360、幻觉 330/360，见 `predictions/qwen2_5_vl_3b_stageb.jsonl` 与 `ratings/ratings_summary_qwen3b_stageb.md`）；【2026-11-26 口径更正：此前误作 6 线，系沿用 P3 60 题审计基线数（含仅 60 题规模、无 Stage B 执行包的 4B）；PLAN v3 阶段 1 定为五线】

## 版本

- v0.1-preview（已发布 2026-11-18）：见 `CHANGELOG.md`。题目 ID（`audit_v0_<作品>_<维度>`）在 v0.x 内稳定不变，承诺全文见 `CONTRIBUTING.md`。
- v1.0 已于 2026-12-16 发布，见 `CHANGELOG.md`。
