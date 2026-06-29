# interactive-prototyping

Generate interactive product prototypes from raw requirements, requirement analysis documents, PRDs, meeting notes, existing prototype feedback, or workflow descriptions.

This skill validates workflows, page structure, states, permissions, exceptions, and interaction details before PRD finalization, after PRD review, or before development handoff.

## Supported output formats

- HTML prototype: default portable clickable format.
- Figma prototype: use Figma tooling when available and explicitly requested.
- Figma-ready specification: fallback when Figma is requested but tooling is unavailable.
- Markdown / Mermaid wireframe: low-fidelity validation fallback.
- Prototype revision notes: when the input is existing prototype feedback.

## Required companion outputs

- Prototype guide for non-technical reviewers.
- Open questions with owner, impact, and blocker status.
- Prototype confirmation checklist.
- Clear source and confirmation status.

## Production rule

If source material is not confirmed, mark the prototype as draft and list assumptions and risks. Do not add AI UI unless AI/Agent scope is confirmed.
## Frontend style rules

- Do not use blue, purple, or adjacent hues as the dominant palette, large background, card fill, or main navigation color.
- A small amount of low-saturation blue may be used as an accent for focus, links, status, or local emphasis.
- Do not use large gradient backgrounds.
- Do not use `border-left` as a layout or emphasis style.
- Use whitespace deliberately and keep hierarchy clear.
- Support light and dark theme switching for HTML prototypes and design specifications.
- Use `3px` border radius for standard UI surfaces.