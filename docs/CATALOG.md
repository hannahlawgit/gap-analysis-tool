# 西财 2025 目录的数据接入

本项目不分发西南财经大学目录文件。把自己有权使用的《高水平学术期刊目录（2025 年修订）》转换为四份 TSV，或者使用已有 `top` skill 所带的四份同结构 TSV。文件名：`A-zh.tsv`、`A-foreign.tsv`、`B-zh.tsv`、`B-foreign.tsv`。默认放在 `data/catalog/`（Git 忽略）。默认启用四表，指定一个分区时只使用该分区；缺所需表则不要声称目录轨完成。

UTF-8 表头（Tab 分隔）：`source`, `section`, `page`, `row`, `discipline`, `title`, `catalog_id`, `grade`, `kind`。`source` 为 A/B，`section` 为 zh/foreign，是目录分区而非论文语言；页码从 1 起算，`row` 是该页使用的目录原序号。刊号保留目录原值，`kind` 用 `journal` / `family`；后者不进入本工具的自动校验。目录重复学科行不计作独立刊物；核实实际索引的 eISSN、别名、来源 ID 后回填规范目录刊名和刊号。不可用普通网页搜索的刊名关键词模拟来源限定。

`examples/catalog/` 只有人工编写的模拟数据，不是西财目录。正式报告不要引用模拟刊名或来源。
