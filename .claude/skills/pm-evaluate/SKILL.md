---
name: pm-evaluate
description: Evaluates how complete the project's document (product scope, idea brief or outcome proposal, per the project type) is, based on the per-question status log written by /pm-validate (log/validation_runs.jsonl). Shows overall and stage-required completion, per-group and per-section completion, top blockers, and the trend across runs in an interactive local HTML report. Refreshed automatically every time /pm-validate runs. Usage - /pm-evaluate <Project>
argument-hint: <Project>
---

# /pm-evaluate: Degree of Completion

**Input:** `<Project>/log/validation_runs.jsonl`, which `/pm-validate` appends to on every run.
**Project type:** `pm.py type <Project>` tells you whether the document is a scope, idea brief or outcome proposal. The scoring below is the same for all types.
**Output:** `<Project>/reports/<Project>_evaluation.html`. It isn't versioned; the trend across runs is shown inside it.

## How completion is scored
- Each template question (from the question index, `pm.py questions`) scores **answered = 1**, **partial = 0.5**, **unanswered = 0**.
- **Section %** is the average over its questions. **Required %** counts only the sections required at the document stage: for scope projects, Product Brief means the [PB] sections and EC means all sections; idea and outcome templates normally tag no section as EC, so every section is required (required % = overall %) unless the template tags later-stage sections `[EC]`. **Overall %** covers every section.
- Section states: complete (100%), partial (above 0%), missing (0%).

## Steps
1. **Guard:** `python3 .claude/pmkit/pm.py check <Project>`. This command is read-only, so there's no confirmation.
2. If `log/validation_runs.jsonl` doesn't exist, say "No document runs yet. Run `/pm-validate <Project>` first." and stop.
3. **Rebuild:** `python3 .claude/pmkit/pm.py build <Project> evaluate`
4. **Log:** `RUN=$(pm.py new-run evaluate)`, then `pm.py log <Project> --run "$RUN" --skill pm-evaluate --step evaluate --type evaluate --status ok --summary "Required <x>% (Δ <d> pts) · overall <y>%"`
5. **Summarize in chat**, reading the numbers from the last line of `validation_runs.jsonl`:
   - required % and overall %, and the change since the previous run
   - completion by template group (scope: Why / Who / What / How / When; idea and outcome: the template's group headings, as listed in the report)
   - the top 5 blockers (required sections with the lowest %) and how many questions are open in each
   - the path: `reports/<Project>_evaluation.html`
   - a reminder that the score is a guide, not a gate: `/pm-scope` can be run at any completion level, and unresolved questions go to its *Open items* section

`/pm-validate` runs this automatically at the end of every run (the reports are rebuilt by `pm.py validate-record`).
