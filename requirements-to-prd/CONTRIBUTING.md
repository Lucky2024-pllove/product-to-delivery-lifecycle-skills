# Contributing to requirements-to-prd

感谢关注本技能。本目录是仓库中的独立 **Agent Skill**，包含 `SKILL.md`、英文镜像、参考资料、评测、脚本、demo 与宿主元数据，不含可执行应用代码。

## 适合贡献的内容

- `SKILL.md` 模板、自检清单、工作流说明的改进
- `references/` 中 PRD 综合、验收、AI 契约和图表规则的修订
- `demo/` 金样与回归记录的更新
- `README.md` / `README.en.md` 的安装、示例提示、安全说明

## 暂不适合通过 PR 提交的内容

- 真实 API 密钥、客户未脱敏数据、私有凭证（见 [SECURITY.md](SECURITY.md)）
- 未经说明的大段第三方文档复制（应保留许可证与出处）

## 提交方式

1. 先开 **Issue** 描述问题或改进方向（小修可直接 PR）。
2. Fork 后基于 `main` 开分支，保持改动聚焦单一主题。
3. PR 说明请包含：**改了什么**、**为什么**、**如何验证**（例如对照 `demo/TEST-RUN.md` 或 SKILL Self-Check）。
4. 若改动影响输出结构，请同步更新 `demo/` 金样或注明「金样待后续迭代」。

## 风格约定

- `SKILL.md` frontmatter 只保留 `name` 与 `description`；`name` 必须等于目录名，`description` 可中英双语并同时说明触发条件与能力边界。
- 保留需求规格的 `PFLOW-{nn}` 和原型的 `FLOW-{nn}`；PRD 不重新编号上游 ID。
- 正文与用户可见交付物默认支持中文；用户明确要求英文时以英文为准。
- Mermaid 遵循 [references/mermaid-compatibility.md](references/mermaid-compatibility.md)。

## 许可证

对本仓库 **原创部分** 的贡献以 [LICENSE](LICENSE)（MIT）为准。
