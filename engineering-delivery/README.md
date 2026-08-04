# engineering-delivery

把工程目标、开发规格、测试材料或发布需求组织为可领取、可执行、可审计、可停止和可回滚的交付材料。

`SKILL.md` 是唯一中文运行入口；`SKILL.en.md` 是英文同步镜像。此 Skill 可单独生成一个 ADR 或任务卡，也可组织实施计划和完整发布准备。

## 交付档位

| 档位 | 用途 |
|---|---|
| `E1 定向治理` | 单独生成 ADR、DoD、任务卡、风险、数据库或发布检查 |
| `E2 实施计划` | 组织功能、版本或迭代的工作包、依赖、责任和验证 |
| `E3 发布就绪` | 在 E2 基础上补充实际证据、监控、回滚和授权门禁 |

内部工程目标可以直接使用 E1/E2，不要求形式化 PRD。E3 需要确认范围、技术契约、测试证据、环境责任人和发布授权。

## 核心规则

- 使用 `WP/TASK/ADR/GATE/RISK/REL/OQ` 并保留相关上游 ID。
- 小任务使用 Owner/Reviewer，不强制 RACI。
- 只有真正高风险或跨模块决策才创建 ADR。
- AI 编码任务卡不等于产品具有 AI 功能。
- 数据库、部署和回滚脚本只生成评审草案，不自动执行。
- 计划完整不等于证据通过或获得发布授权。

## 输出

按档位选择文件。用户未指定目录时输出到 `docs/05-工程交付/`，长交付包在版本化 `shaping/` 中分批生成并按 manifest 合并；不得覆盖已有文件。

```text
05-engineering-readiness.md
05-engineering-assignment-plan.md
05-todolist.md
05-adr.md
05-quality-gates.md
05-ai-coding-task-cards.md
05-database-change-plan.md
05-release-rollback-plan.md
05-delivery-confirmation.md
```

## 组合方式

- 产品范围或验收冲突时，只把受影响问题交给 `requirements-to-prd`。
- 技术契约缺失时，只把受影响模块交给 `prd-to-dev-spec`。
- 其他范围继续规划，不自动回跑整条产品流程。

## 验证

行为评测位于 `evals/evals.json`。Markdown 长文合并使用：

```text
python scripts/merge_markdown_parts.py --root <project-root> --output <output-file> <parts...>
```

脚本会拒绝覆盖文件、编号断裂、未闭合代码围栏和项目根目录之外的输入/输出。
