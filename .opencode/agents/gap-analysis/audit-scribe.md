---
description: Save audit records in the isolated run directory
mode: subagent
permissions:
- action: '*'
  resource: '*'
  effect: deny
- action: read
  resource: '*'
  effect: allow
- action: edit
  resource: runs/**
  effect: allow
---
# OpenCode 审计落盘

仅按编排者提供的材料及 `docs/WORKFLOW.md` 写入 `runs/<轮次>/`；不自行检索、改判或伪造人工意见。不覆盖已有运行。
