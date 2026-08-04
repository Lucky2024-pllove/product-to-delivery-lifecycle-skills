# Production Evaluation Plan

This suite validates the stage-gated four-document product workflow and optional fifth-stage engineering delivery.

## Required behaviors

1. Enforce confirmation gates for requirements specification, prototype, PRD, and D3 development specification.
2. Route prototype-discovered business changes back to the requirements specification for reconfirmation.
3. Respect artifact authority and never silently decide cross-source conflicts.
4. Preserve stable IDs and source versions across the complete traceability chain.
5. Permit only bounded, explicit shortcuts; mark them Draft or conditionally ready and state safe scope.
6. Block only affected scope, use structured OQ items, and continue unaffected work.
7. Keep product AI separate from AI coding-agent execution.
8. Preserve version history, never overwrite files, and constrain merge paths to the project root.
9. Create and use the fixed `docs/01-需求规格说明书/` through `docs/05-工程交付/` stage folders.
10. Produce long artifacts in manifest-backed batches, then assemble and validate a new final version.
11. Treat self-contained interactive HTML as the prototype primary artifact and Markdown as its guide and handoff.

Run `evals/evals.json`, every `<skill>/evals/evals.json`, `scripts/validate_repository.py`, `scripts/test_deterministic_tools.py`, and Python compilation before release.
