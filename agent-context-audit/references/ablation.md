# Blinded instruction ablation

## Freeze the design

- Select one or two representative repository tasks with observable outcomes. Freeze prompts, a 0–10 scoring rubric with fixed weights, build commands, and independent acceptance and edge-case probes before generating solutions. Keep private probes outside the runner checkout.
- Use one clean baseline commit with any proposed compiler, lint, or test enforcement already present in every condition. Save the baseline SHA and each exact text overlay. Use A for the original scoped instructions and skills, B for task-domain instructions and skills, and C for minimal root instructions with zero optional skills or agent-document overlays. Keep required permissions and repository behavior identical. If varying a skill would also vary executable tools, hold tools constant or report the confound.
- Predeclare primary metrics, pass gates, minimum improvement, invalidation rules, and total budget. A practical example is a gain of at least 2 points over the accepted smaller version on the median across runs for each task, with no loss on required probes. A different threshold can be set before runs begin.

## Run and audit

- Run three fresh sessions per condition per task in randomized order, each from a reset or disposable checkout with the same model, reasoning settings, prompt, tools, time and token limits, and dependency versions. Count timeouts and unsuccessful solutions under the prespecified scoring rules. Disable shared conversation history, memory, or retrieval that can reveal another condition, the judge materials, or earlier solutions.
- Check that the runtime applies the intended instruction and skill overlay. Record automatic injection and skill discovery separately from observed file reads, and record visibility gaps. Check parent instructions, user-level skill paths and shared caches for unintended exposure. Mark contaminated runs invalid under the predeclared rules. If isolation, independent judging, or the run budget is unavailable, report the gap and the resulting limits on inference.

## Score and decide

- Give an independent judge the frozen rubric, the task prompt, and a shuffled packet of candidate diffs and required build artifacts. Generate each diff against its own prepared baseline so the packet contains only agent-made changes. Use opaque IDs and remove branch names, SHAs, run commentary, and other identifying metadata where this preserves task-relevant changes. Record any remaining cues as blinding limitations. Keep the group mapping private until scores are locked. Run the frozen probes separately in an isolated environment and combine results using the preset rubric.
- Report individual scores, per-task medians, probe failures, cost and time, invalid runs, and documented access to each item. Separate observed instruction effects from hypotheses. A file with no observed reads may still have been injected, indexed, or indirectly accessed.
- Compare C with B, then compare the accepted smaller version with A. Keep longer text only where the preregistered rule supports it. Three runs per condition provide limited evidence. Treat missing controls, conflicting tasks, or insufficient valid runs as inconclusive for the affected decision. Recommend targeted probes or enforcement for recurring failures and apply deletions only within the authorized scope.
