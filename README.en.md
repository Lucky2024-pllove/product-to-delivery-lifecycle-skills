# product-to-delivery-lifecycle-skills

A stage-gated skill suite for product definition, interaction validation, development documentation, and optional engineering delivery.

## Standard route

```text
Raw requirements
  → confirmed requirements specification
  → confirmed prototype
  → baselined PRD
  → development specification
  → engineering delivery (optional)
```

| Stage | Skill | Main output |
|---|---|---|
| 1 | `requirements-specification` | `01-requirements-specification.md` |
| 2 | `interactive-prototyping` | `02-interactive-prototype-v<version>.html` plus Markdown guide and handoff |
| 3 | `requirements-to-prd` | `03-prd.md` and traceability |
| 4 | `prd-to-dev-spec` | `04-development-spec.md`, tests and tasks |
| 5 optional | `engineering-delivery` | Work packages, gates, release and rollback artifacts |

See [PRODUCTION-WORKFLOW.md](PRODUCTION-WORKFLOW.md) for gates, feedback loops, artifact authority, and authorized shortcuts.

## Ownership

- Requirements specification owns business intent, scope, rules, NFRs, and acceptance intent.
- Prototype owns pages, interaction flows, interface states, and feedback.
- PRD owns the consolidated release scope, priority, and cross-artifact product decisions.
- Development specification owns modules, APIs, data, algorithms, tests, and implementation tasks.
- Downstream artifacts never silently override upstream decisions.

Bounded audits, backend-only topics, defects, and internal engineering objectives may use explicit shortcuts, but remain `Draft` or `Conditionally ready` until normal gates are satisfied.

## Default folders

Use `docs/01-需求规格说明书/`, `docs/02-交互原型/`, `docs/03-产品PRD/`, `docs/04-开发规格/`, and `docs/05-工程交付/`. Create missing stage folders before writing. Generate long artifacts as manifest-backed modules under versioned `shaping/`, then assemble a new final version without overwriting files. The prototype primary artifact is self-contained interactive HTML; its guide and handoff remain Markdown.

## Validation and safety

Run root and skill-specific evals, YAML/JSON checks, link checks, and script syntax checks before release. Never include secrets, production credentials, or private customer data. Database, deployment, and rollback scripts remain review-only drafts.
