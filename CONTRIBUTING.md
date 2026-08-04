# Contributing

本仓库是一个生产级 Skill monorepo，包含四个阶段 Skill 和一个可选工程交付 Skill。欢迎通过 Issue / PR 改进流程、模板、评测和文档。

贡献者名单见 [CONTRIBUTORS.md](CONTRIBUTORS.md)。

## 仓库结构

| 子目录 | 技能 | 何时修改 |
|---|---|---|
| [requirements-specification/](requirements-specification/) | 原始需求 -> 需求规格说明书 | 需求分析、拆解、规则、NFR、验收与确认 |
| [interactive-prototyping/](interactive-prototyping/) | 已确认需求规格 -> 交互式原型 | HTML/Figma、线框、原型确认和 PRD 交接 |
| [requirements-to-prd/](requirements-to-prd/) | 需求规格 + 原型 -> PRD | 版本范围、优先级、综合决策和追踪 |
| [prd-to-dev-spec/](prd-to-dev-spec/) | 需求规格 + 原型 + PRD -> 开发规格 | 接口、数据、状态、测试和任务 |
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

各技能专项评测：

```text
requirements-to-prd/evals/evals.json
interactive-prototyping/evals/evals.json
prd-to-dev-spec/evals/evals.json
engineering-delivery/evals/evals.json
```

按改动范围运行专项 eval；共享契约、ID、目录、交接或能力边界变化时，再运行根级跨技能 eval。标准产品场景必须按阶段门禁回归，授权快捷场景单独验证降级状态。

提交前至少运行：

```bash
python scripts/validate_repository.py
python scripts/test_deterministic_tools.py
python -m py_compile scripts/validate_repository.py scripts/test_deterministic_tools.py requirements-specification/scripts/merge_markdown_parts.py requirements-specification/scripts/prepare_artifact_workspace.py requirements-to-prd/scripts/merge_markdown_parts.py requirements-to-prd/scripts/prepare_artifact_workspace.py interactive-prototyping/scripts/merge_markdown_parts.py interactive-prototyping/scripts/prepare_artifact_workspace.py interactive-prototyping/scripts/assemble_html_prototype.py interactive-prototyping/scripts/validate_prototype.py prd-to-dev-spec/scripts/merge_markdown_parts.py prd-to-dev-spec/scripts/prepare_artifact_workspace.py engineering-delivery/scripts/merge_markdown_parts.py engineering-delivery/scripts/prepare_artifact_workspace.py
```

按 `skill-creator` 的完整标准，静态结构检查通过不等于生产验收完成。生产发布前应运行 eval、保存输出、生成 reviewer 页面，并由用户 review 结果。

## 文档一致性要求

如果新增、删除或改名技能，需要同步更新：

- 根 [README.md](README.md)
- [README.en.md](README.en.md)
- [PRODUCTION-WORKFLOW.md](PRODUCTION-WORKFLOW.md)
- 根级 `evals/evals.json`
- 对应子技能的 `SKILL.md`、`references/`、`evals/`

如果改变稳定 ID 的归属或命名，还要同步更新五份共享 `references/production-pipeline-rules.md`、五份共享 `references/artifact-output-rules.md`、中英文 Skill/README、demo 金样和追踪示例。

## 许可证

本仓库原创部分以根目录 [LICENSE](LICENSE) MIT 许可证为准。
