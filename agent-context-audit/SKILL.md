---
name: agent-context-audit
description: Audit a codebase for agent-facing instructions such as AGENTS.md, Cursor rules, skills, and architecture guidance. Use to report redundant context, propose enforceable replacements, or measure instruction value with blinded ablation.
---

# Audit agent context

Default to a read-only report. Apply changes only when the user authorizes implementation. Review the proposed removal list with the user if their authorization leaves the affected files unclear. Preserve unrelated user changes and documentation with human, legal, operational, or tooling consumers.

## Inventory and classify

1. Locate applicable root and nested instructions, including linked documents and local agent configuration. Start with `python3 <skill-folder>/scripts/inventory.py <repo>` for candidate paths and exact on-disk byte counts. Check custom instruction paths, linked files, ignored project-local instructions, and runner-injected instructions separately. Record anything outside the available scope as unverified.
2. Record each file's byte size, scope, and known consumers. Classify each distinct instruction with a file and line reference:
   - **Redundant** when code, types, or existing checks already express the same rule. Cite the source of truth.
   - **Enforceable** when a type, API, linter, test, or CI check can express the rule. Identify the smallest enforcement point and a concrete case it should reject.
   - **Judgment** when the rule depends on context, intent, or trade-offs. Record the decision it supports and the shortest wording that preserves it.
3. Recommend changes at instruction level. A document with multiple consumers may need a shorter agent entry point or a narrower reference even when some of its contents are redundant. Check references and loaders before proposing file removal.

## Enforce and measure

- For authorized implementation, add or reuse enforcement first. Verify a conforming case passes and the targeted violation fails through the normal entry point. Keep the textual variants available for evaluation from a common commit with the same enforcement.
- Read [the ablation protocol](references/ablation.md) when designing or running an evaluation. Use it to predefine tasks, scoring, retention thresholds, and budget before launching runs. Record a plan when independent runs or judging are unavailable.
- Apply authorized pruning when the source evidence or the predeclared evaluation rule supports it. Preserve necessary operational and safety instructions. Defer evaluation-dependent removals when results are incomplete or inconclusive. Convert recurring, mechanically detectable failures into checks when authorized.

## Report

Give the inventory with byte counts, source evidence, recommended action and replacement for each instruction. If an evaluation ran, include the preregistered rule, per-task and per-condition scores, check failures, observed file reads and injected context, measured costs when available, and the retention decision. Distinguish verified unread files from files whose reads could not be observed. List proposed removals separately from changes actually applied.

Method inspired by the workflow shared by [Lauren (@poteto)](https://x.com/poteto).
