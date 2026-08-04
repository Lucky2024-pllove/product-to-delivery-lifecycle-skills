# requirements-to-prd

Synthesize a confirmed requirements specification and confirmed prototype into the PRD for a release.

Profiles are `P1 PRD readiness audit`, `P2 Scoped PRD`, and `P3 Complete PRD`. P3 requires both upstream gates. P1/P2 shortcuts remain Draft or conditionally ready.

Trace `FR/BR/NFR/PFLOW/AC → PAGE/FLOW/INT/STATE → PRD version and release scope`. Never silently decide conflicts: route business-definition issues to `requirements-specification` and interaction issues to `interactive-prototyping`.

Use `docs/03-产品PRD/` by default. Generate long PRDs as manifest-backed modules under versioned `shaping/`. Behavioral evals are in `evals/evals.json`.
