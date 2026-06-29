# Contributing to interactive-prototyping

Change this skill when prototype generation, prototype formats, interaction validation, Figma fallback behavior, prototype confirmation, or prototype evals need improvement.

## Update checklist

- Keep `SKILL.md` frontmatter name equal to `interactive-prototyping`.
- Update `README.md` and `README.en.md` when supported inputs or formats change.
- Update `evals/evals.json` when behavior changes.
- Keep AI UI conditional on confirmed `AI-enhanced` or `AI-core` classification.
- Do not make Figma mandatory; provide Figma-ready fallback when tooling is unavailable.

## Testing

Run or manually review the prompts in `evals/evals.json`. Check that outputs include prototype artifact/specification, guide, open questions, and confirmation checklist.