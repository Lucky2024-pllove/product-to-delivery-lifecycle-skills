# interactive-prototyping

Generate interactive product prototypes from raw requirements, requirement analysis documents, PRDs, meeting notes, existing prototype feedback, or workflow descriptions.

This skill is a product validation skill. It helps stakeholders confirm workflows, page structure, states, permissions, exceptions, and interaction details before PRD finalization, after PRD review, or before development handoff.

## Inputs

Supported inputs:

- Raw product requirement
- Confirmed requirement analysis document
- Confirmed or draft PRD
- Meeting notes
- Existing HTML/Figma prototype
- Screenshot or prototype feedback
- Workflow or page description

When the source is not confirmed, the output must be marked as draft and include assumptions, risks, open questions, and confirmation checklist.

## Output formats

| Format | Rule |
|---|---|
| HTML prototype | Default portable format. Create a self-contained `.html` file when a clickable prototype is useful. |
| Figma prototype | Use Figma tooling when available and explicitly requested. |
| Figma-ready specification | Use when Figma is requested but no Figma tooling is available. Include pages, frames, components, states, interactions, naming, layout guidance, and handoff notes. |
| Markdown / Mermaid wireframe | Use for low-fidelity validation or early workflow discussion. |
| Prototype revision notes | Use when the input is existing prototype feedback. |

## Default files

```text
02-interactive-prototype.html
02-prototype-guide.md
02-prototype-confirmation.md
02-prototype-open-questions.md
```

## AI / Agent rule

Do not add AI UI by default. Add AI/Agent interface only when the product classification is confirmed as `AI-enhanced` or `AI-core`, or the user explicitly confirms AI is in scope.

## Evaluation

Dedicated eval prompts live in:

```text
evals/evals.json
```

Run these evals before treating the skill as production-ready.
## 前端样式规范

- 禁止把蓝色、紫色及相近色作为主色、大面积背景、主要卡片填充或主导航颜色。
- 允许少量低饱和蓝色作为点缀色，用于焦点、链接、状态或局部强调。
- 禁止大面积渐变色背景。
- 禁止使用 `border-left` 作为布局或强调样式。
- 页面交互需要体现留白艺术，保持层级清楚、信息不过度拥挤。
- HTML 原型和设计规格应支持亮/暗主题切换。
- 所有常规圆角统一使用 `3px`。