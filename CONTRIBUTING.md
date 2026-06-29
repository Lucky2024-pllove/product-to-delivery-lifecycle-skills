# Contributing

本仓库是一个生产级 Skill monorepo，包含四个可独立挂载、也可串联使用的 Agent Skill。欢迎通过 Issue / PR 改进流程、模板、评测和文档。

贡献者名单见 [CONTRIBUTORS.md](CONTRIBUTORS.md)。

## 仓库结构

| 子目录 | 技能 | 何时修改 |
|---|---|---|
| [requirements-to-prd/](requirements-to-prd/) | 需求输入 -> 需求分析 / PRD | 需求拆解、JTBD、AI/Agent 分类、PRD 结构、验收标准 |
| [interactive-prototyping/](interactive-prototyping/) | 产品输入 -> 交互式原型 | HTML 原型、Figma-ready 规格、低保真线框、原型确认清单、原型反馈修订 |
| [prd-to-dev-spec/](prd-to-dev-spec/) | PRD / 原型 -> 开发说明 / 任务 / 测试用例 | 研发交接、接口/数据/状态设计、测试用例、开发确认单 |
| [engineering-delivery/](engineering-delivery/) | 已确认材料 -> 工程交付执行 | 分工、todolist、DoD、质量门禁、发布/回滚、AI 编码任务卡 |

跨技能的生产流程规则见 [PRODUCTION-WORKFLOW.md](PRODUCTION-WORKFLOW.md)。技能专属规则以对应子目录的 `SKILL.md` 和 `references/` 为准。

## 提交流程

1. 先确认改动属于哪个子技能；跨技能模板联动需要在 PR 中说明影响链路。
2. 单次 PR 聚焦一个主题，例如“补充原型评测”“优化 AI 分类规则”“更新 PRD 输出结构”。
3. PR 说明应包含：改了什么、为什么改、如何验证。
4. 不要提交密钥、token、真实客户数据、未脱敏业务材料或生产数据库导出。
5. 如果改动 `SKILL.md` 的触发描述，应考虑补充或更新 eval。

## Eval 回归

根级生产评测：

```text
evals/evals.json
```

`interactive-prototyping` 专项评测：

```text
interactive-prototyping/evals/evals.json
```

推荐回归顺序：

```text
requirements-to-prd
-> interactive-prototyping
-> prd-to-dev-spec
-> engineering-delivery
```

按 `skill-creator` 的完整标准，静态结构检查通过不等于生产验收完成。生产发布前应运行 eval、保存输出、生成 reviewer 页面，并由用户 review 结果。

## 文档一致性要求

如果新增、删除或改名技能，需要同步更新：

- 根 [README.md](README.md)
- [README.en.md](README.en.md)
- [PRODUCTION-WORKFLOW.md](PRODUCTION-WORKFLOW.md)
- 根级 `evals/evals.json`
- 对应子技能的 `SKILL.md`、`references/`、`evals/`

## 许可证

本仓库原创部分以根目录 [LICENSE](LICENSE) MIT 许可证为准。