# product-to-delivery-lifecycle-skills

面向产品、原型、研发、测试和工程交付的全生命周期 Skill 套件，用于把产品输入逐步转化为需求分析、交互式原型、PRD、开发说明、开发任务清单、测试用例和工程交付材料。

这不是单一 Prompt，而是四个可单独挂载、也可串联使用的 `SKILL.md` 子技能。

## 四个技能

| 阶段 | 技能目录 | 核心用途 | 主要产物 |
|---|---|---|---|
| 1 | [requirements-to-prd/](requirements-to-prd/) | 从原始需求、会议纪要、业务想法中生成需求分析和 PRD；判断 Traditional / AI-enhanced / AI-core；使用 JTBD 梳理用户任务 | 需求分析文档、PRD、自然语言辅导文档、待确认问题、确认清单 |
| 2 | [interactive-prototyping/](interactive-prototyping/) | 从原始需求、需求分析、PRD、会议纪要、已有原型反馈生成交互式原型 | HTML 原型、Figma-ready 原型规格、低保真线框说明、原型说明、原型确认清单 |
| 3 | [prd-to-dev-spec/](prd-to-dev-spec/) | 把已确认或待确认 PRD 转成研发可执行材料 | 开发说明文档、开发任务清单、测试用例、开发确认清单 |
| 4 | [engineering-delivery/](engineering-delivery/) | 把产品和技术材料转成工程交付执行材料 | 分工计划、todolist、DoD、质量门禁、发布/回滚清单、可选 AI 编码任务卡 |

## 推荐生产流程

```text
需求输入
-> requirements-to-prd：需求分析文档 + 待确认问题 + 用户确认
-> interactive-prototyping：交互式原型 + 原型说明 + 用户确认
-> requirements-to-prd：正式 PRD + PRD 确认清单
-> prd-to-dev-spec：开发说明 + 开发任务清单 + 测试用例
-> engineering-delivery：工程分工 + todolist + 质量门禁 + 交付检查
```

该流程是推荐路径，不是强制路径。用户可以从任意阶段开始；如果跳过某个阶段，输出中必须标记跳过内容、当前假设、风险和仍需用户确认的问题。

## AI / Agent 设计原则

不是每个需求都需要 AI/Agent 设计。所有产品需求都应先判断类型：

| 类型 | 含义 | 文档规则 |
|---|---|---|
| Traditional | CRUD、表单、流程、报表、权限、配置等确定性系统 | 不写 AI/Agent 章节，只说明 AI/Agent 不在范围内 |
| AI-enhanced | 产品不用 AI 也能成立，但 AI 可增强摘要、提取、分类、推荐、草稿、语义搜索等 | 写 AI 能力边界、人工确认、置信度、回退、权限、审计、评估指标 |
| AI-core | 产品核心价值依赖 LLM 推理、生成、工具调用、多步骤 Agent 或模型驱动工作流 | 写完整 Agent 流程、工具、Prompt、评估、监控、安全、回滚和 human-in-loop |

模型可以先自动判断，但必须允许用户确认或改判。若用户未确认，AI/Agent 分类应标为 `Pending confirmation`，不得把 AI 特定实现任务当成已确认范围。

## interactive-prototyping 输出格式

`interactive-prototyping` 不只支持 HTML。

| 格式 | 使用场景 | 规则 |
|---|---|---|
| HTML 原型 | 默认格式，适合快速评审、离线打开、验证交互 | 优先输出自包含 HTML 文件 |
| Figma 原型 | 用户明确要求 Figma，且当前环境有 Figma 插件/工具 | 使用 Figma 工具创建或更新原型 |
| Figma-ready 规格 | 用户要 Figma，但当前环境没有 Figma 工具 | 输出页面、组件、状态、交互、命名、Auto Layout 建议和跳转关系 |
| Markdown / Mermaid 线框 | 早期低保真验证或不需要可点击页面 | 输出页面结构、流程图、状态表和交互说明 |
| 原型修订说明 | 已有 HTML/Figma/截图/业务反馈 | 输出修订后的交互逻辑、差异说明和确认清单 |

默认文件名建议：

```text
02-interactive-prototype.html
02-prototype-guide.md
02-prototype-confirmation.md
02-prototype-open-questions.md
```

## 每个阶段的共同输出要求

每个阶段除主文档外，都应同时输出或明确说明：

1. 技术人员/机器可读的结构化文档。
2. 面向非技术用户的自然语言辅导文档。
3. 待确认问题清单，问题编号建议使用 `OQ-{nn}`。
4. 用户确认清单，说明确认后才能进入下一阶段的内容。

## 输出目录和覆盖规则

如果用户指定输出目录，所有产物写入该目录。

如果用户未指定，默认写入与当前阶段对应的目录：

```text
PRD/
Prototype/
Dev-Spec/
Engineering-Delivery/
```

例如 `requirements-to-prd` 默认写入 `PRD/`，`interactive-prototyping` 默认写入 `Prototype/`，`prd-to-dev-spec` 默认写入 `Dev-Spec/`，`engineering-delivery` 默认写入 `Engineering-Delivery/`。

不得覆盖已有文件。遇到同名文件时使用版本号或时间戳，例如：

```text
03-prd-v0.2.md
02-interactive-prototype-v2.html
```

## 仓库结构

```text
product-to-delivery-lifecycle-skills/
├── README.md
├── README.en.md
├── PRODUCTION-WORKFLOW.md
├── evals/
├── requirements-to-prd/
│   ├── SKILL.md
│   └── references/
├── interactive-prototyping/
│   ├── SKILL.md
│   ├── references/
│   └── evals/
├── prd-to-dev-spec/
│   ├── SKILL.md
│   └── references/
└── engineering-delivery/
    ├── SKILL.md
    └── references/
```

## 使用示例

| 目标 | 示例提示 |
|---|---|
| 需求分析和 PRD | `请使用 requirements-to-prd，基于以下需求输出需求分析、JTBD、AI/Agent 分类、待确认问题和 PRD。` |
| 生成交互原型 | `请使用 interactive-prototyping，基于这份 PRD 生成可交互原型、原型说明和确认清单。` |
| 生成 Figma 规格 | `请使用 interactive-prototyping，输出 Figma-ready 原型规格；如果有 Figma 工具则创建 Figma 原型。` |
| PRD 转开发说明 | `请使用 prd-to-dev-spec，把这份 PRD 转成开发说明、开发任务清单和测试用例。` |
| 工程交付 | `请使用 engineering-delivery，基于开发说明和测试用例输出分工计划、todolist、质量门禁和发布检查清单。` |

## 评测与验收

根级生产评测文件：

```text
evals/evals.json
evals/EVALS.md
```

`interactive-prototyping` 专属评测文件：

```text
interactive-prototyping/evals/evals.json
```

按 `skill-creator` 的完整标准，静态结构通过还不等于生产验收完成。生产发布前应运行 eval，生成评测结果，并让用户 review 输出质量。

## 安全和隐私

不要提交业务机密、真实客户数据、API Key、模型密钥、数据库账号、生产连接串等敏感内容。

数据库相关能力只生成脚本草案、迁移/回滚/校验建议，不直接连接或修改目标数据库。

## 许可证

MIT，参见 [LICENSE](LICENSE)。
