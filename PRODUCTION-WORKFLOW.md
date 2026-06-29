# Production Pipeline Rules

Use these rules across the requirement-to-delivery skill suite.

## 1. Standard gated workflow

Recommended full path:

```text
Raw requirement
-> Requirement analysis document
-> user confirmation
-> interactive-prototyping: Interactive prototype
-> user confirmation
-> PRD
-> user confirmation
-> Development specification, development task list, test cases
-> user confirmation
-> Engineering delivery plan, todolist, quality gates, optional AI coding task cards
```

The flow is recommended, not mandatory. A user may start from any stage or skip stages, but skipped gates must be marked as assumptions and risks.

## 2. Every stage has four outputs

For every stage, produce or explicitly account for:

1. A structured technical/machine-readable document.
2. A natural-language guide for non-technical stakeholders.
3. An open-question list using `OQ-{nn}` with owner, impact, and blocker status.
4. A confirmation checklist stating what the user must confirm before the next stage.

## 3. AI/Agent classification gate

Before adding AI/Agent design, classify the product/feature:

| Type | Meaning | Documentation rule |
|---|---|---|
| Traditional | CRUD, forms, workflow, reports, permissions, deterministic configuration | Do not add AI/Agent chapters; state that AI/Agent is not in scope. |
| AI-enhanced | Product works without AI, but AI helps with summary, extraction, classification, semantic search, drafts, recommendations, risk hints | Add AI capability list, human confirmation, confidence/fallback, permissions, audit, evaluation. |
| AI-core | Core value depends on LLM reasoning/generation, autonomous or multi-step Agent tool use, model-driven workflow | Add full Agent workflow, tools, prompts, evaluation, monitoring, safety, rollback, human-in-loop. |

The model should make an initial classification and explain the reason. The user must be able to confirm or override it. If the user does not confirm but asks to continue, mark the classification as `Pending confirmation` and block implementation of AI-specific work until confirmed.

## 4. JTBD requirement analysis

Requirement analysis must include a practical JTBD table:

| Role | Situation | Motivation | Expected progress | Functional job | Emotional job | Social job |
|---|---|---|---|---|---|---|

Use JTBD to explain why users need the capability, not as theoretical filler.

## 5. Output folder and naming

If the user specifies an output folder, write all artifacts there. If not, use the stage-specific default folder: `PRD/` for requirement analysis and PRD, `Prototype/` for interactive prototype work, `Dev-Spec/` for development handoff artifacts, and `Engineering-Delivery/` for engineering execution artifacts.

Never overwrite existing files. Add version suffixes such as `-v0.2`, `-v2`, or a timestamp.

Recommended stage files:

```text
01-requirement-analysis.md
01-requirement-analysis-guide.md
01-open-questions.md
02-interactive-prototype.html
02-prototype-guide.md
02-prototype-confirmation.md
03-prd.md
03-prd-guide.md
03-traceability-matrix.md
04-development-spec.md
04-development-guide.md
04-development-task-list.md
04-test-cases.md
04-development-confirmation.md
05-engineering-assignment-plan.md
05-engineering-delivery-guide.md
05-todolist.md
05-delivery-checklist.md
05-ai-coding-task-cards.md
```

## 6. Large-document strategy

When the expected output is large, generate in chunks:

1. Create chapter or module drafts.
2. Check consistency: scope, IDs, FA/FR/AC/TC traceability, AI classification, open questions.
3. Merge into the final document.
4. Produce a concise change/merge summary.

Do not produce one giant document in a single pass when it risks losing context or traceability.

## 7. Shortcut risk statement

When a user skips an upstream stage, include this note in the output:

```markdown
> Shortcut risk: This document was generated without a confirmed {missing stage}. The following sections contain assumptions and must be reviewed before downstream use: ...
```

## 8. Baseline status

All generated artifacts are Draft until the user confirms them. Use:

- Draft
- In Review
- Confirmed
- Baselined
- Changed after baseline

Do not hand off a document as a development baseline unless the user has confirmed it or explicitly asks for a draft handoff with risk notes.

## Prototype skill

Use [interactive-prototyping/](interactive-prototyping/) for prototype work. The skill accepts raw requirements, confirmed requirement analysis, PRDs, meeting notes, existing prototype feedback, and workflow descriptions.

Prototype output is multi-format: HTML is the default portable format; Figma output is supported when Figma tooling is available; Figma-ready specifications and Markdown/Mermaid wireframes are valid fallbacks when direct Figma creation is unavailable.
## Prototype frontend style rules

`interactive-prototyping` must apply the shared visual rules: no dominant blue/purple or adjacent hues, no large gradient backgrounds, no `border-left` emphasis pattern, deliberate whitespace, light/dark theme support, and `3px` border radius. Small low-saturation blue accents are allowed only for focus, links, status indicators, or local emphasis.
