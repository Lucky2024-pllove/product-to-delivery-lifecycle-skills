# Artifact Output And Batching Rules

Apply these rules to every stage artifact.

## Fixed stage folders

| Skill | Default folder |
|---|---|
| `requirements-specification` | `docs/01-需求规格说明书/` |
| `interactive-prototyping` | `docs/02-交互原型/` |
| `requirements-to-prd` | `docs/03-产品PRD/` |
| `prd-to-dev-spec` | `docs/04-开发规格/` |
| `engineering-delivery` | `docs/05-工程交付/` |

Use the user-selected project root. Otherwise use the current explicit project root. Do not discover a
workspace by scanning unrelated parent or sibling directories. Before writing, create the stage folder
with `scripts/prepare_artifact_workspace.py`. Reuse existing folders and never overwrite an existing
final artifact.

## Long-artifact workspace

For a long artifact, create `shaping/<artifact-version>/` below the stage folder and maintain:

```text
_module-plan.md
_context-summary.md
_artifact-manifest.json
part-001-<module>.md
part-002-<module>.md
...
```

- `_module-plan.md` records module order, purpose, source, output file, status, and review requirement.
- `_context-summary.md` keeps only cross-module constraints, terminology, decisions, stable IDs, source
  versions, and open questions needed by later modules.
- `_artifact-manifest.json` records artifact type, version, ordered parts, source baselines, and expected
  final output.
- Generate one logical module at a time. Load only relevant source sections plus the context summary.
- Pause only for a blocking decision or when the user requests review-gated batching. Otherwise continue
  automatically through the module plan.
- Do not append directly to the final artifact.

Merge Markdown with `scripts/merge_markdown_parts.py`. The merge must reject missing, duplicate, empty,
non-contiguous, or unplanned parts; require numbering from `001`; validate Markdown fences and one
document-level H1; and atomically create a new final file.

## Prototype exception

The prototype primary artifact is a self-contained interactive HTML file. Build it from a manifest,
HTML fragments, CSS, and JavaScript with `scripts/assemble_html_prototype.py`; do not concatenate HTML
with the Markdown merger. Keep prototype guide, handoff, validation, and confirmation records in
Markdown and batch them with the normal Markdown rules when needed.

## Version and safety

- Prefer stable ASCII final filenames with a version suffix inside the fixed Chinese stage folder.
- Keep all inputs, parts, temporary files, and outputs under the declared project root.
- Mark missing facts `[待确认]`; never invent source status or passed evidence.
- Preserve parts and manifests after assembly for audit, recovery, and scoped revision.
