---
name: prd-to-dev-spec
description: Synthesize a baselined requirements specification, confirmed interactive prototype, and baselined PRD into implementable, testable, traceable development specifications. Use for development documentation, readiness audits, detailed or technical design, API/data design, pseudocode, test cases, task derivation, or dev-spec revision. A complete specification requires all three product baselines; bounded audits or non-UI topics may be explicitly downgraded to Draft. This skill does not redefine product goals, business rules, or interaction behavior and does not execute coding, database changes, deployment, or release.
---

# Product Baselines to Development Specification

Translate the requirements specification, prototype, and PRD into technical contracts that engineers and coding agents can implement and validate consistently.

## Mandatory rules

1. Read `references/production-pipeline-rules.md` and `references/artifact-output-rules.md` first.
2. D3 requires the baselined requirements specification, confirmed prototype, and baselined PRD. D1/D2 shortcuts must state missing inputs, impact, and safe scope.
3. Trace product decisions to the three upstream artifacts or an approved change record; never turn a technical preference into a product fact.
4. Respect artifact authority. If sources conflict without approved precedence, block only affected scope and route the issue to its owner.
5. Preserve upstream IDs and add stable `MOD`, `FUNC`, `API`, `DATA`, `TC`, `TASK`, and `OQ` IDs.

## Profiles

| Profile | Goal | Gate |
|---|---|---|
| `D1 Readiness audit` | Identify gaps, conflicts and safe scope | Any bounded evidence |
| `D2 Scoped specification` | Specify a feature, module, API, data or test topic | Confirmed evidence for the target scope |
| `D3 Complete specification` | Prepare a development-ready release package | All three product baselines |

D1/D2 may be `Draft` or `Conditionally ready`; D3 cannot replace a missing gate with risk acceptance.

## Workflow

1. Record all three sources, versions, statuses, scope, owners, technical environment, constraints and destination.
2. Decompose scope into `MOD/FUNC`, use cases, dependencies, `API`, and `DATA`; cover permissions, states, transactions, idempotency, concurrency, errors and boundaries.
3. Trace `FR/BR/NFR/AC → PAGE/FLOW/INT/STATE → PRD version/scope → MOD/FUNC → API/DATA → TC/TASK`.
4. Define function goals, inputs/outputs, rules, interfaces, data reads/writes, errors, observability, permissions and NFRs. Interface-related functions must cite confirmed interaction IDs.
5. Add pseudocode only for complex logic. Keep database schema, migration, validation and rollback as review-only drafts.
6. Add model/prompt contracts, evaluation, failure handling, fallback, cost and latency only for applicable product AI.
7. Derive `TC` from acceptance, rules, exceptions and boundaries. Generate `TASK` for D3 or explicit task-decomposition requests.
8. Validate source-version consistency before implementation consistency. Do not silently decide upstream conflicts.
9. Mark `Ready for development`, `Conditionally ready`, or `Not ready` and record uncovered scope.

Route requirement conflicts to `requirements-specification`, interaction conflicts to `interactive-prototyping`, consolidated release decisions to `requirements-to-prd`, and execution governance to `engineering-delivery`.

## Default files

```text
04-development-readiness.md
04-development-spec.md
04-development-guide.md
04-development-task-list.md
04-test-cases.md
04-open-questions.md
04-development-confirmation.md
```

Use `docs/04-开发规格/` by default. Prepare it with `scripts/prepare_artifact_workspace.py`; generate long specifications as manifest-backed modules under versioned `shaping/`, then merge them with `scripts/merge_markdown_parts.py`. Never overwrite files. Database scripts remain review-only drafts.

## Self-check

- [ ] All three source versions, statuses, scope, environment and assumptions are explicit.
- [ ] Full cross-artifact traceability is complete.
- [ ] No technical preference became a product fact and no conflict was silently resolved.
- [ ] D3 gates are enforced.
- [ ] Tests, tasks, uncovered scope and readiness are explicit.
