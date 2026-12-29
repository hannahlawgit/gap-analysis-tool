---
description: 双轨研究空白核验（原宽范围反证检索＋西财目录检索）
mode: primary
permissions:
- action: '*'
  resource: '*'
  effect: deny
- action: read
  resource: '*'
  effect: allow
- action: glob
  resource: '*'
  effect: allow
- action: grep
  resource: '*'
  effect: allow
- action: question
  resource: '*'
  effect: allow
- action: subagent
  resource: gap-analysis/gap-extractor
  effect: allow
- action: subagent
  resource: gap-analysis/gap-verifier
  effect: allow
- action: subagent
  resource: gap-analysis/gap-scout
  effect: allow
- action: subagent
  resource: gap-analysis/audit-scribe
  effect: allow
---
# OpenCode 编排入口

读取 `.agents/skills/gap-analysis/SKILL.md` 和 `docs/WORKFLOW.md` 并执行。按工作流顺序委派各阶段（只核验时只委派 verifier），其角色 ID 用 `gap-analysis/gap-extractor`、`gap-analysis/gap-verifier`、`gap-analysis/gap-scout`。仅在允许落盘时，委托 `gap-analysis/audit-scribe` 在 `runs/<轮次>/` 保存；不得自行写入。
