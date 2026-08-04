# Contributing to prd-to-dev-spec

感谢关注本技能。本目录是仓库中的独立 **Agent Skill**，包含 `SKILL.md`、英文镜像、参考资料、评测、脚本、demo 与宿主元数据。它按 D1/D2/D3 和当前请求产出开发规格证据，不强制固定文件套装，也不含可执行应用代码。

## 适合贡献的内容

- `SKILL.md` 章节结构、Operating Rules、Self-Check 的改进
- `references/` 专题指南（开发说明结构、功能细节、伪代码、用例设计、确认单、AI 实施、数据库脚本规范等）
- `demo/` 输入与轻量金样的更新
- `README.md` / `README.en.md` 的使用示例与兼容说明
- `agents/openai.yaml` 的宿主适配示例（注明目标平台）

## 暂不适合通过 PR 提交的内容

- API Key、数据库连接串、生产 JWT、未脱敏个人数据样例（见 [SECURITY.md](SECURITY.md)）
- 与 PRD 范围无关的大段臆造需求（技能应强调 FR/AC 可追溯）

## 提交方式

1. 大改前先开 **Issue**；文档小修可直接 PR。
2. Fork 后基于 `main` 开分支，单次 PR 聚焦一个主题。
3. PR 说明包含：**改动摘要**、**验证方式**（对照 `SKILL.md` Self-Check 或 `demo/TEST-RUN.md`）。
4. 若调整默认交付物结构，请同步更新 `demo/` 金样或在 PR 中说明后续跟进。

## 风格约定

- `SKILL.md` frontmatter 只保留 `name` 与 `description`；`name` 必须等于目录名，`description` 可中英双语并同时说明触发条件与能力边界。
- 保持 `FR/BR/NFR/AC → PAGE/FLOW/INT/STATE → PRD版本/范围 → MOD/FUNC/API/DATA/TC/TASK` 追溯；不得为不存在的上游文档制造 ID。
- Mermaid 遵循 [references/mermaid-compatibility.md](references/mermaid-compatibility.md)。

## 许可证

贡献以 [LICENSE](LICENSE)（MIT）为准。
