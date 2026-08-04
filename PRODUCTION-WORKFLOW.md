# Product-to-Delivery Stage-Gated Workflow

## Standard product route

```text
Raw requirements
  → requirements-specification
  → confirmed requirements specification
  → interactive-prototyping
  → confirmed prototype
  → requirements-to-prd
  → baselined PRD
  → prd-to-dev-spec
  → development specification
  → engineering-delivery (optional)
```

| Stage | Primary skill | Required standard input | Main output | Gate |
|---|---|---|---|---|
| 1 Requirement definition | `requirements-specification` | Raw ideas, evidence, meetings, changes | Requirements specification | `Confirmed`, then frozen as `Baselined` for formal downstream use |
| 2 Interaction validation | `interactive-prototyping` | Confirmed requirements specification | Prototype and interaction handoff | `Confirmed`, ready for PRD |
| 3 Product baseline | `requirements-to-prd` | Baselined requirements specification + confirmed prototype | PRD and traceability | `Baselined` |
| 4 Development documentation | `prd-to-dev-spec` | Baselined requirements specification + confirmed prototype + baselined PRD | Development specification, tests, tasks | Ready for development |
| 5 Delivery governance | `engineering-delivery` | Confirmed development specification and evidence | Work packages, gates, release/rollback | Optional; required for governed release |

## Controlled feedback

- Prototype findings that change business scope, rules, NFRs, or acceptance return to `requirements-specification` and require reconfirmation.
- PRD synthesis never silently resolves a conflict between the requirements specification and prototype.
- Development specification routes each conflict to the artifact that owns the decision.
- Preserve versions and stable IDs across every revision.

## Authorized shortcuts

Standalone audits, backend-only contracts, defects, and internal engineering objectives may skip irrelevant stages only when the request is bounded. Mark the result `Draft` or `Conditionally ready`, state the missing evidence and safe scope, and never claim full-product or release readiness.

## Artifact authority and traceability

```text
GOAL/NEED → FR/BR/NFR/PFLOW/AC
          → PAGE/FLOW/INT/STATE
          → PRD version and release scope
          → MOD/FUNC/API/DATA
          → TC/TASK/WP/GATE/evidence
```

Use `Draft`, `In Review`, `Confirmed`, `Baselined`, and `Changed after baseline`. Removed IDs become `Retired` and are never reused.

## Artifact workspace

Use the project root selected by the user. Otherwise use the current explicit project root; do not
scan unrelated parent or sibling directories. Store stage outputs under:

```text
docs/01-需求规格说明书/
docs/02-交互原型/
docs/03-产品PRD/
docs/04-开发规格/
docs/05-工程交付/
```

Create a missing stage directory before writing. Generate long artifacts as numbered modules under
`shaping/<artifact-version>/`, validate the module plan and manifest, then assemble the final artifact
without overwriting an existing version. The prototype stage assembles a self-contained HTML primary
artifact; its guide, handoff, validation, and confirmation records remain Markdown.
