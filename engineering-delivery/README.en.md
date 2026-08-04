# engineering-delivery

Turn engineering objectives, dev specs, tests, or release needs into claimable, executable, auditable, stoppable, rollback-aware delivery artifacts.

`SKILL.md` is the canonical Chinese runtime file; `SKILL.en.md` is the synchronized English mirror. The skill can produce one ADR or task card, an implementation plan, or a release-ready package.

## Profiles

- `E1 Targeted governance`: one ADR, DoD, task card, risk, database, or release check.
- `E2 Implementation plan`: work packages, dependencies, owners, evidence, and stop conditions.
- `E3 Release ready`: E2 plus actual evidence, monitoring, rollback, and authorization gates.

Preserve upstream IDs and use `WP/TASK/ADR/GATE/RISK/REL/OQ`. Do not force RACI or ADRs for small work, confuse coding agents with product AI, invent passed evidence, or execute database/deployment/production actions.

Use the requested output folder or `docs/05-工程交付/`, with long-delivery modules under versioned `shaping/`. Never overwrite existing files.

Run behavior evaluations from `evals/evals.json`. Merge long Markdown artifacts with:

```text
python scripts/merge_markdown_parts.py --root <project-root> --output <output-file> <parts...>
```
