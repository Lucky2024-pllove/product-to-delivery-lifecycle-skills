## Summary

Describe what changed and why.

## Scope

- Affected skill(s) and profile(s):
- Related issue:
- User-visible behavior change:

## Consistency checklist

- [ ] `SKILL.md` frontmatter still contains only `name` and `description`, and `name` matches the folder.
- [ ] Chinese and English Skill/README content remains semantically aligned where affected.
- [ ] Shared ID ownership, output folders, capability boundaries, and collaboration rules remain consistent.
- [ ] Relevant `references/`, `evals/`, demo artifacts, and `agents/openai.yaml` were updated.
- [ ] No fixed stage package or mandatory waterfall was introduced unintentionally.

## Validation

- [ ] `python scripts/validate_repository.py`
- [ ] Changed Python scripts compile and relevant positive/negative fixtures pass.
- [ ] Generated outputs or screenshots were reviewed when behavior changed.

## Security and licensing

- [ ] No secret, credential, customer data, internal URL, production export, or unlicensed third-party content is included.
- [ ] Database, deployment, rollback, and production actions remain review-only unless explicitly in scope and authorized.
