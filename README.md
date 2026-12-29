# Gap Analysis v2｜双轨研究空白核验

用社科综述的获批文献池、逐篇笔记和正文抽取候选研究空白，经宽范围反证检索、西财目录专项核验、四维可行性侦察后，由研究者逐条裁决。可对单条候选只核验、不落盘。本项目是在 W4 课程 gap-analysis 工作流基础上的改进，不自动生成正式研究问题或假设。

| 课堂版 | 改进版 |
|---|---|
| 池内抽取，单轨找池外反证和最近邻 | 保留宽轨；目录轨先按来源限刊再检索。目录外反证仍有效，目录无命中不提高新颖性 |
| 核验报告记录总体范围 | 分轨记录实际查询、覆盖和缺口；Python 离线核对目录页、行、刊名、刊号与级别 |
| 按 OpenCode 角色编排 | 增加原生 Codex TOML 角色与 skill；不支持委派时仍可在单会话顺序运行 |

## 1. 不上网、不装依赖的最小示例

从仓库根目录执行（Python 3.11+；本地和 CI 使用 3.13）：

```shell
python scripts/check_top.py examples/demo-hits.json --catalog-dir examples/catalog --table A-foreign
python -m unittest discover -s tests -v
```

模拟数据预期输出 `record_count: 1` 和 `ok: true`。把副本里的刊号改成 `1111-1111`，则返回 `ok: false` 和退出码 `1`。`examples/` 中是虚构刊名和虚构文章，只用于验证目录行的匹配逻辑，不是实际检索结果。

## 2. 用 Codex 或 OpenCode 运行

**Codex**：将本仓库作为项目根目录打开，启动新会话，调用 `$gap-analysis`。可直接用单会话流程；如果希望委派，请在提示中明确写“使用子代理”，主会话会按需调用 `.codex/agents/` 中的三个原生角色。界面若未显示 skill，可明确让 Codex 读取 `.agents/skills/gap-analysis/SKILL.md`。Codex 的角色指令是职责约定，**不是每角色的硬性工具限制**；工具可用性由当前运行环境与配置决定。

**OpenCode**：在本仓库启动后选择 `gap-analysis/orchestrator`。它与 Codex 共用 [工作流](docs/WORKFLOW.md) 和 [双轨核验协议](docs/PROTOCOL.md)，由 OpenCode 的 Scribe 负责经授权的落盘。若安装版本不接受项目角色，请先用 `opencode debug agents --standalone` 确认是否加载；不要自行放宽权限。若编辑工具用绝对路径且拒绝写入，保留不落盘模式，或在本地仅为 Scribe 补充项目 `runs/` 的绝对写入规则。

首次正式使用，把获批池、笔记和综述正文放在本地 `inputs/`，或在提示中传入三者的路径。只核验示例：

> $gap-analysis 只核验我提供的候选 G-001，不落盘。候选：〔研究空白及具体范围〕；锚点：〔文献键、页码或笔记位置〕；获批池与笔记在 `inputs/review/`。目录轨只用 A-foreign，分别报告两个轨道的实际检索式、覆盖、最近邻和反证。不能限刊就注明原因，不进入侦察。

真实目录轨需准备 [本地目录 TSV](docs/CATALOG.md) 和支持来源字段或刊内检索的入口。没有 TSV 或没有合适入口时，目录轨明确标为无法执行；宽轨仍可运行。不要把普通网页检索中附加刊名视为严格限刊。支持同一候选、同一锚点和同一时间窗的前后对照。

### 目录记录格式

`top-<批次>.json` 是数组；所有必填值均为字符串。`candidate_id` 是候选 ID；`table` 是 `A-zh`、`A-foreign`、`B-zh` 或 `B-foreign`；`page`、`row`、`grade`、`journal`、`catalog_id` 填目录规范字段；`article_title`、`article_source` 与 `journal_source` 分别是实际论文题名、论文出处及用于复核刊物身份的来源。`[]` 只表示未提交可核验条目，不能用来推断文献不存在。离线脚本不验证论文、DOI、检索是否执行或文章能否推翻候选；仍需人工复核。

## 3. 发布内容和署名

仓库含 Codex/OpenCode 入口、核验协议、离线校验脚本、合成示例和测试。自己的综述、论文、Zotero 缓存、API 密钥、目录原文及 TSV、运行日志不属于发布内容；`data/`、`inputs/`、`runs/` 的本地材料默认忽略。发布前检查 `git status --short` 与 `git ls-files`，不要强制加入这些文件。

方法来源：Müller-Bloch & Kranz（2015）及课程 W4 gap-analysis；目录轨设计参考本地 `top` skill。未附第三方论文、课堂讲义或期刊目录。发布前确认对所发代码及课程衍生材料拥有授权，并选择适用许可证；当前不代用户授予开源许可。

## 4. 本地验证范围

本机 Codex app-server 已发现项目的 skill；三个 TOML 角色通过静态解析测试。OpenCode 已加载全部五个项目角色。离线示例和六项测试通过。尚未在 Codex 实际发起模型委派或用真实文献完成双轨检索；不把这些检查当作端到端验收。
