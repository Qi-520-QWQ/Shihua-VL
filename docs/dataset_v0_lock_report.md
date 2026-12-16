# 阶段 B：dataset v0 正式锁定报告（P2）

**锁定结论：正式锁定成立。**2026-11-18 23:14 CST，P1 v0.1 preview 发布后（仓库 Qi-520-QWQ/Shihua-VL，22:37 CST），按 PLAN v2 执行 P2 正式锁定：360 条（120 件×3 维）定位为 **v1.0 主评测集**，**禁止用于训练**（评测集不是训练池）。原 60 题审计集仍为开发层（dev），两层分层报告、不混平均。

## 一、产出

| 项目 | 内容 |
| --- | --- |
| 数据集 | `data/stage_b/dataset_v0.jsonl`，360 行，1,115,152 字节 |
| SHA256 | `e80ae81c5da5d7f81355f20d3e13b64dcc2e1c674bf51591df04396d8c35268a` |
| 组装与校验脚本 | `data/stage_b/assemble_dataset_v0_lock.py`（由 B14 草案脚本机械改编，见第五节方法注） |
| 完整校验日志 | `data/stage_b/dataset_v0_lock_validation.log`（404 行，`validation_exit_code: 0`，`validation_failed_checks_final: []`） |
| 版本 | 每行 `version` 记 `v1.0`；每行新增 `usage` 记 `evaluation_only` |

## 二、相对草案（B14）的锁定变更

| 变更 | 内容 |
| --- | --- |
| 换入 | `cma_156183`（夏山，仿董源，传黄公望，CMA 1992.1），3 行，split `val`，朝代 `yuan`、题材 `landscape`；题干与参考答案已于 B15 起草并逐条验出处 |
| 换出 | `met_36135`，3 行移出锁定集；其题干与参考答案保留在草案文件（`questions_draft.jsonl` 121 行、`reference_answers_draft.jsonl` 363 行）中作备用，不删除 |
| split 重分 | 38 件按重解后 lock 同步（清单见第三节）；锁定后数据集与 lock 主集 split/朝代/题材不一致均为 0 |
| 权利 | `source.rights_statement` / `rights_evidence` 按件取自 B16 权利矩阵（`rights_matrix_stage_b.csv`），不再用机构级通用声明 |
| 朝代桶 | `cma_149125` yuan→ming（B14 已落地）；`cma_148851` 维持 yuan（B15 复核：CMA period 明记 Yuan dynasty，late 1200s 约 1290 年代晚于 1271；答案已写“宋末元初之交”） |

## 三、分布与 split

| 朝代桶 | 作品数 |
| --- | --- |
| `song` | 30 |
| `yuan` | 30 |
| `ming` | 30 |
| `qing` | 30 |

| 题材 | 作品数 |
| --- | --- |
| `landscape`（山水） | 48 |
| `figure`（人物） | 36 |
| `bird_flower_animals`（花鸟） | 36 |

| split | 行数 | 作品数 |
| --- | --- | --- |
| `train` | 240 | 80 |
| `val` | 60 | 20 |
| `test` | 60 | 20 |

### split 重分完整清单（38 件，方向：草案 split → 锁定 split）

| artwork_id | 草案 | 锁定 |
| --- | --- | --- |
| `cma_137207` | `train` | `val` |
| `cma_137208` | `test` | `train` |
| `cma_137210` | `test` | `train` |
| `cma_137211` | `test` | `train` |
| `cma_137212` | `test` | `train` |
| `cma_144829` | `test` | `train` |
| `cma_145010` | `train` | `val` |
| `cma_145426` | `train` | `val` |
| `cma_145987` | `train` | `test` |
| `cma_146713` | `test` | `train` |
| `cma_149119` | `val` | `test` |
| `cma_149125` | `val` | `train` |
| `cma_149391` | `test` | `train` |
| `cma_149412` | `train` | `test` |
| `cma_149414` | `train` | `test` |
| `cma_149606` | `train` | `test` |
| `cma_149615` | `train` | `test` |
| `cma_149617` | `train` | `test` |
| `cma_149658` | `test` | `train` |
| `cma_149956` | `val` | `test` |
| `cma_152555` | `test` | `train` |
| `cma_152556` | `val` | `test` |
| `cma_159731` | `train` | `val` |
| `cma_163127` | `val` | `test` |
| `met_35984` | `test` | `train` |
| `met_36002` | `train` | `val` |
| `met_36095` | `test` | `train` |
| `met_36103` | `val` | `test` |
| `met_36453` | `train` | `val` |
| `met_39545` | `train` | `val` |
| `met_39557` | `train` | `val` |
| `met_40081` | `train` | `val` |
| `met_44632` | `val` | `test` |
| `met_49127` | `val` | `train` |
| `met_49448` | `val` | `train` |
| `met_72769` | `train` | `val` |
| `met_754013` | `val` | `train` |
| `met_853797` | `val` | `train` |

## 四、校验结论（终验）

组装脚本自带校验（`--validate-only` 独立重跑亦通过，exit 0）＋独立复核（另写校验，不复用组装脚本代码路径），两路一致：

| 校验项 | 结果 |
| --- | --- |
| 数据集行数 / 唯一 `(artwork_id, dimension)` / 唯一 `id` | 360 / 360 / 360 |
| 作品数 / 每件恰好 3 维 | 120 / 120 |
| 维度计数 | `mingwu` 120、`bimo` 120、`yixiang` 120 |
| 与 lock 主集共同作品 / split/朝代/题材不一致 / 独有件 | 120 / 0 / 0 / 0（双向） |
| 题干泄漏（朝代词／题名全串／首作者） | 0 命中 |
| 全文 U+FFFD | 0 |
| evidence 引文总数 / 逐字命中 | 424 / 424，不匹配 0 |
| `answerable` / `evidence_insufficient` | 355 / 5（5 条与草案相同：`cma_139448_bimo`、`cma_147930_mingwu`、`cma_149956_mingwu`、`met_36103_mingwu`、`met_853797_mingwu`） |
| 空 evidence 行 | 122（104 纯画面依据＋5 拒答＋13 其余，口径与 B14 一致） |
| 图片齐全 / SHA256 逐件实算一致 | 120/120；`derived_sha256` 与图片实算一致 360/360 |
| 权利矩阵逐件状态 | CMA `verified_cc0` 98 件、Met `verified_public_domain` 22 件；360 行权利声明与矩阵逐字一致 |
| `version` / `usage` | `v1.0` 360 行；`evaluation_only` 360 行 |
| 输入完整性复查 | 8 个输入文件组装前后 SHA256 无变化 |

## 五、方法注

- 锁定脚本 `assemble_dataset_v0_lock.py` 由 B14 草案脚本（`assemble_dataset_v0.py`，已验证）机械改编：只改选集来源（lock 主集）、split 来源（lock）、权利来源（B16 矩阵）、版本号与 usage 字段、以及校验期望值；其余连接、泄漏、引文、图片校验逻辑逐字沿用。安全网为脚本自带 60 余项断言校验（exit 0）＋独立复核（另写校验，不复用组装脚本代码路径；全过），两路一致才落盘。
- 草案文件 `dataset_v0_draft.jsonl`（360 行，含 `met_36135`、旧 split、机构级权利声明）保留不动，供对照；锁定版为新建文件 `dataset_v0.jsonl`，不覆盖草案。
- 120 件与 20 件审计集（dev_audit）重叠处：本锁定集为 120 件主评测集；审计集 20 件不在其中，work_id 映射与分层报告口径按 PLAN v2 执行（P4 发布时落实）。

## 六、后续

- P2 完成；P4 v1.0 发布（约 420 题＋矩阵＋脚本）待审批包与用户点头后执行。
- P5 反馈窗口自 P1 发布日（2026-11-18）起算 45 天。
- 分支 R 仍冻结：C1 已达成（评测包已公开），C2–C6 待核（C6 扩容收费/时效/数据影响三问未完成核查）。
