# Contributing to interactive-prototyping

Change this skill when prototype generation, fidelity selection, high-fidelity quality gates, prototype formats, interaction validation, interaction handoff, Figma fallback behavior, prototype confirmation, or prototype evals need improvement.

## Update checklist

- Keep `SKILL.md` frontmatter name equal to `interactive-prototyping`.
- Treat `SKILL.md` as the only runtime source and keep its Chinese and English trigger phrases current. Keep `SKILL.en.md` semantically equivalent section by section for English readers.
- Keep `README.md` and `README.en.md` semantically equivalent when positioning, boundaries, inputs, outputs, fidelity levels, question rules, or frontend rules change.
- Update `evals/evals.json` when behavior changes.
- Keep AI UI conditional on confirmed `AI-enhanced` or `AI-core` classification.
- Do not make Figma mandatory; provide Figma-ready fallback when tooling is unavailable.
- Keep production code, backend work, databases, formal test cases, deployment, and release outside this skill.
- Preserve the frontend style rules in both languages: no dominant blue/purple, no large gradient background, no `border-left` emphasis, deliberate whitespace, light/dark themes, and `3px` standard radius.
- Preserve L1/L2/L3 selection logic and require visual, content, interaction, state, device, and consistency checks before labeling an artifact L3.
- Keep target-device validation scope-aware; never add mobile or desktop solely because an artifact is L3.
- Preserve PAGE/FLOW/CMP/INT/STATE/OQ IDs across revisions and include a version-difference record.
- Run `scripts/validate_prototype.py` against both fixtures after changing prototype rules or the validator.

## Testing

Run or manually review `evals/evals.json`. Check the confirmed-requirements gate, exploratory Draft behavior, L1/L2/L3 quality, version differences, requirement-to-interaction mappings, business-change feedback, confirmation, and PRD handoff status.
