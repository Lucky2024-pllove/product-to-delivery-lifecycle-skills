# product-to-delivery-lifecycle-skills

面向产品、设计、研发、测试和工程交付的阶段门禁式 Skill 套件。标准主流程分为四个文档阶段，工程交付作为可选第五阶段。

## 标准流程

```text
原始需求
  → 已确认/已基线需求规格说明书
  → 已确认交互式 HTML 原型及交接
  → 已基线 PRD
  → 可开发的开发规格
  → 工程交付（可选）
```

| 阶段 | Skill | 主要职责 | 主产物 |
|---|---|---|---|
| 1 | [requirements-specification/](requirements-specification/) | 需求分析、拆解、业务规则、NFR、验收和确认 | `01-requirements-specification.md` |
| 2 | [interactive-prototyping/](interactive-prototyping/) | 信息架构、页面、交互流程、状态和原型验证 | `02-interactive-prototype-v<version>.html` + Markdown 引导/交接文档 |
| 3 | [requirements-to-prd/](requirements-to-prd/) | 综合已确认需求规格与原型，形成版本产品基线 | `03-prd.md` |
| 4 | [prd-to-dev-spec/](prd-to-dev-spec/) | 综合需求规格、原型与 PRD，形成技术契约 | `04-development-spec.md` |
| 5（可选） | [engineering-delivery/](engineering-delivery/) | 分工、门禁、ADR、发布与回滚治理 | `05-*` 工程交付材料 |

详细门禁、反馈回路和快捷工作规则见 [PRODUCTION-WORKFLOW.md](PRODUCTION-WORKFLOW.md)。

## 核心原则

- 需求规格拥有业务目标、范围、规则、NFR 和验收意图。
- 原型拥有页面、交互流程、界面状态和反馈。
- PRD 拥有当前版本范围、优先级和跨文档产品决策。
- 开发规格拥有模块、接口、数据、算法、测试和开发任务。
- 下游不得静默覆盖上游；冲突返回对应 Owner 确认。
- 局部审计或后台专题可以授权快捷处理，但只能标记草案或有条件就绪。

## 默认目录

```text
docs/
├── 01-需求规格说明书/
├── 02-交互原型/
├── 03-产品PRD/
├── 04-开发规格/
└── 05-工程交付/
```

每个 Skill 在写入前先检查并创建对应目录。过程文件放入阶段目录的
`shaping/<产物版本>/`，长文档先按模块生成分片，再校验并原子合并。不得覆盖现有
文件，使用版本号或时间戳保留历史。交互原型以自包含 HTML 为主产物，Markdown
用于引导、交接、验证和确认。

## 使用示例

| 目标 | 示例提示词 |
|---|---|
| 需求规格 | `请使用 requirements-specification，把这些材料整理为可确认的需求规格说明书。` |
| 原型 | `请使用 interactive-prototyping，根据已确认需求规格生成 L2 可交互原型并输出确认交接。` |
| PRD | `请使用 requirements-to-prd，综合这份需求规格说明书和已确认原型生成 PRD。` |
| 开发规格 | `请使用 prd-to-dev-spec，综合需求规格、原型和 PRD 生成开发规格、测试与任务。` |
| 工程交付 | `请使用 engineering-delivery，根据开发规格生成分工、质量门禁和发布回滚计划。` |

## 验证

根级评测位于 `evals/`，各 Skill 的专项评测位于各自 `evals/`。发布前应校验 YAML、JSON、内部链接、脚本语法，并运行阶段门禁与冲突回路评测。

## 安全

不要提交业务机密、真实客户数据、API Key、模型密钥、数据库凭证或生产连接串。数据库、部署和回滚脚本只生成可评审草案，不自动执行。
