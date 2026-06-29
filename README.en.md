<div align="center">
  <h1>product-to-delivery-lifecycle-skills</h1>
  <p>
    <strong>Requirements -> Analysis -> Prototype -> PRD -> Dev spec -> Engineering delivery</strong><br>
    A product-to-delivery lifecycle skill suite for cross-team collaboration across product, prototyping, engineering, QA, and delivery. It is a production-oriented monorepo of open <strong>SKILL.md</strong> packs for agents. It turns product inputs into requirement analysis, interactive prototypes, PRDs, development specifications, test cases, task lists, and engineering delivery materials. Each subdirectory can be mounted alone or used in sequence.
  </p>
</div>

[Chinese](./README.md) | `monorepo` | `skill` | `prd` | `prototype` | `dev-spec` | `engineering`

---

## What this solves

Product work often needs a traceable document chain, not isolated chat output. This repository splits the path into four mountable skills so teams can start from raw requirements, a confirmed PRD, a prototype review, or engineering-ready materials.

## Four-skill pipeline

```mermaid
flowchart LR
  R[Raw requirement or product input] --> S1[requirements-to-prd]
  S1 --> A[Requirement analysis + confirmation]
  A --> S2[interactive-prototyping]
  S2 --> P[Interactive prototype + confirmation]
  P --> S1B[requirements-to-prd]
  S1B --> PRD[Confirmed PRD]
  PRD --> S3[prd-to-dev-spec]
  S3 --> D[Dev spec + task list + test cases]
  D --> S4[engineering-delivery]
  S4 --> E[Assignment plan + todolist + quality gates]
```

| Step | Directory | Input -> output | Notes |
|:--:|---|---|---|
| 1 | [requirements-to-prd/](requirements-to-prd/) | Raw requirements -> requirement analysis and PRD | JTBD, FA/FR/AC, AI/Agent classification gate, open questions, confirmation checklist |
| 2 | [interactive-prototyping/](interactive-prototyping/) | Raw requirements, requirement analysis, PRD, meeting notes, existing prototype feedback -> interactive prototype | HTML by default; Figma when tooling is available; Markdown/Mermaid low-fidelity fallback |
| 3 | [prd-to-dev-spec/](prd-to-dev-spec/) | Confirmed PRD/prototype -> development specification, task list, test cases | Traceability, UI states, APIs, data model, implementation notes |
| 4 | [engineering-delivery/](engineering-delivery/) | Approved materials -> assignments, todolist, quality gates, delivery checklist | RACI, DoD, review/release gates, optional AI coding task cards |

## Prototype formats

`interactive-prototyping` is multi-format:

- HTML is the default portable interactive prototype format.
- Figma is supported when the environment has Figma tools/plugins and the user asks for Figma output.
- If Figma tooling is unavailable, output a Figma-ready prototype specification: pages, components, variants, states, interaction links, naming, layout notes, and handoff guidance.
- Markdown tables and Mermaid diagrams are valid low-fidelity fallbacks for early validation.

## Quick start

Mount only the subdirectory you need in your agent skills path.

| Goal | Mount | Sample prompt |
|---|---|---|
| Requirement analysis and PRD | `requirements-to-prd/` | "Use requirements-to-prd to analyze this requirement, classify Traditional/AI-enhanced/AI-core, and produce confirmation questions." |
| Interactive prototype | `interactive-prototyping/` | "Use interactive-prototyping to create a clickable prototype from this PRD and output a prototype guide and confirmation checklist." |
| PRD to development package | `prd-to-dev-spec/` | "Use prd-to-dev-spec to produce the development specification, task list, and test cases." |
| Engineering delivery | `engineering-delivery/` | "Use engineering-delivery to create assignments, todolist, quality gates, and release checklist." |

## Repository layout

```text
product-to-delivery-lifecycle-skills/
├── README.md / README.en.md
├── PRODUCTION-WORKFLOW.md
├── evals/
├── requirements-to-prd/
├── interactive-prototyping/
├── prd-to-dev-spec/
└── engineering-delivery/
```

Each skill directory should contain `SKILL.md`, `references/`, and where useful `evals/`, `demo/`, `README`, `CONTRIBUTING`, and `SECURITY` files.

## Evaluation

Root production evals live in [evals/evals.json](evals/evals.json). The interactive prototype skill also has dedicated eval prompts in [interactive-prototyping/evals/evals.json](interactive-prototyping/evals/evals.json).

Static skill structure is not the same as production acceptance. Before release, run the skill-creator eval loop and review the generated outputs.

## Security and privacy

Do not commit secrets, private business data, API keys, model credentials, database credentials, or production data exports. Database work should produce draft scripts for human review, not connect directly to target databases.

## License

MIT. See [LICENSE](LICENSE).