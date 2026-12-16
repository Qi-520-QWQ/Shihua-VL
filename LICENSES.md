# 许可说明（LICENSES）

- **代码**（`scripts/`）：MIT License。
- **标注与评测数据**（`data/`、`ratings/`、`predictions/`、`failures/cases/` 内的文字内容）：
  CC-BY-4.0（署名 Shihua-VL / Qi-520-QWQ）。
- **图像**：本包不分发原图。两层图像的逐件权利声明与证据链接见各自数据文件中的 `source.rights_statement` 和 `source.rights_evidence`。
  - 开发层（60 题，20 件作品）见 `data/items.jsonl`。The Metropolitan Museum of Art（Met）15 件、Cleveland Museum of Art（CMA）5 件，均按馆方 Open Access 声明以 CC0 使用。
  - 主评测集（360 题，120 件作品）见 `data/dataset_v0.jsonl`。CMA 98 件为 CC0，Met 22 件为公共领域，逐件核查结果见 `docs/dataset_v0_lock_report.md`。
  - `failures/cases/` 中的缩略图按对应原图的 CC0 或公共领域声明使用。
- **基模权重**：本包不含任何模型权重；InternVL2.5-2B 权重请从 OpenGVLab 官方仓库获取，
  遵循其原始许可。
