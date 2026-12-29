---
name: gap-analysis
description: 对社科综述做研究空白抽取、双轨文献核验、四维可行性侦察与人工裁决；也可只复核已知候选或运行离线演示。
---

# Gap Analysis

从仓库根目录读取 `docs/WORKFLOW.md` 与 `docs/PROTOCOL.md`。默认仅在当前对话返回结果；开始前确认素材、运行模式及是否允许落盘。需要目录轨时读 `docs/CATALOG.md`，绝不以宽轨查询代替限刊查询。

在 Codex 支持委派的会话中，用户明确要求使用子代理时，依次调用 `gap-extractor`、`gap-verifier`、`gap-scout`（只核验模式只用 verifier）。相互依赖的阶段不并行；只提供完成任务所需的材料。无法调用子角色时，按各角色 TOML 的 `developer_instructions` 顺序执行并标记“单会话”，不要声称委派已发生。只有主会话在获准时写入指定运行目录。
