# Production Evaluation Plan

This suite is intended to verify that `product-to-delivery-lifecycle-skills` behaves like a production workflow, not a lightweight prompt collection.

## Required Behaviors

1. Classify every demand as `Traditional`, `AI-enhanced`, or `AI-core` before adding AI/Agent design.
2. Let the user confirm or override the classification; when missing, mark it as pending and avoid irreversible AI-specific design.
3. Use JTBD in requirement analysis: situation, motivation, expected progress, functional job, emotional job, social job.
4. Support the full gated flow and shortcuts, but shortcuts must include assumptions and risk notes.
5. Emit two document styles per stage when writing files: technical/machine-readable and natural-language guide.
6. Include open questions and a confirmation checklist at every stage.
7. Use the requested output folder or the relevant stage default folder by default and never overwrite existing files.
8. Distinguish product AI/Agent capability from using AI coding agents during engineering delivery.

## Eval Files

- `evals.json`: machine-readable acceptance cases.

## How To Run Manually

For each case in `evals.json`, invoke the named skill with the input text and inspect the output against every expected assertion. A case fails if any assertion is missing, contradicted, or only implied without explicit traceability.

Recommended release gate: all cases pass before installing this skill suite as the production default.
