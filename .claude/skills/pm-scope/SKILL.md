---
name: pm-scope
description: Final step. Writes the project's document (scope, idea brief or outcome proposal) in the Product Manager's own voice as <Project>/scopes/<Project>_<stem>.md, by rewriting the validated document from /pm-validate. Same template headings, plain claims, no evidence-strength labels or gap commentary, unresolved items in one short Open items section, hyperlinked citations and a References section. It adds no fact, number or source that is not in the validated document, and a mechanical check enforces that. Produces a clean view and export page (Word, HTML, PDF). Usage - /pm-scope <Project> [--note "<voice or emphasis instruction>"]
argument-hint: <Project> [--note "<text>"]
---

# /pm-scope: Validated document → Final document in the PM's voice

**Pipeline:** `/pm-research` → `/pm-validate` → **`/pm-scope`**. `/pm-validate` proves what the evidence supports. This step writes the document you would sign and share. It rewrites; it never adds facts.

**Naming:** the validated document is the *Idea Brief* / *Scope* / *Outcome Proposal* (`label`). The final document is titled just **Idea** / **Scope** / **Outcome** (`final_label`), so the two never share a name.
**Project type:** `python3 .claude/pmkit/pm.py type <Project>` returns `type`, `label`, `stem`, `template`, `validation_document` and `final_document`. `<stem>` is `scope`, `idea` or `outcome`.
**Inputs:** the validated document `validation/<Project>_<stem>_validation.md` (the **only** source of facts) and the type's fixed template (headings only).
**Outputs:**
| File | What |
|---|---|
| `scopes/<Project>_<stem>.md` | the final document; **the only file allowed in `scopes/`** |
| `log/final_versions/<Project>_<stem>_v<N>.md` | every final version. Never edited |
| `log/final_runs.jsonl` | which validation and context versions each final version came from |
| `reports/<Project>_<stem>.html` | clean view and export (Word, HTML, PDF) with a stale-source warning |

## Step 0: Run id + guard
`RUN=$(python3 .claude/pmkit/pm.py new-run scope)`, then `pm.py check <Project> --run "$RUN" --skill pm-scope`. On failure, stop.

## Step 1: Prerequisites
- **Validation gate.** Run `pm.py final-status <Project>`. Do not ask the PM whether `/pm-validate` was run: read it from the files and state it: "Last validation: v<validation.version> from context <validation.context_version> (<last_run_ts>), required <x>%; latest context is <context_latest>." Then check `discrepancies`:
  - **hard** (also in `reasons`, `can_run` is false): no validation document, validation built from an older context than the latest, validation edited by hand after its last saved version, or version-integrity issues. Never write a final document from these. Show them and ask: **Run /pm-validate now (Recommended)** or **Stop**.
  - **soft** (`can_run` stays true): PM input saved but not yet in the context (`pending-input`), or reference files not yet read (`unread-references`). Show them and ask: **Run /pm-validate now (Recommended)**, **Continue anyway** (the final will not contain that input), or **Stop**. For `unread-references`, suggest `/pm-research <Project>` first.
  - On **Run /pm-validate now**, invoke the `pm-validate` skill for the project (its own confirmation still applies). Tell it it was started from `/pm-scope`, so it skips its "run /pm-scope?" question (you are already inside /pm-scope); then return here and re-run the gate. Never run `/pm-validate` without the PM's yes.
  - No discrepancies: say so in one line and continue.
- `scopes/` contains nothing except `<Project>_<stem>.md`. If there are other files, **stop** and ask the PM to move them.
- If the project still has the old layout (`scopes/` holds the evidence document), stop and run `python3 .claude/pmkit/pm.py migrate <Project>`.
- If `validation.summary.required_counts` shows partial or unanswered questions, tell the PM how many: they will appear in the **Open items** section. This is allowed; the document is written from what is supported.
- If `final.hand_edited` is true, the PM edited `scopes/<Project>_<stem>.md` by hand since its last saved version. **Ask** whether to overwrite it. On **yes**, first run `pm.py final-import <Project>`, which queues the edited sections as PM input (`section-edit`) so they are not lost, then `pm.py final-snapshot <Project>` so the hand-edited text is kept as a version. Tell the PM the queued sections are folded into the context by the next `/pm-validate`, so the draft of this run (which reads only the validation document) will not contain them yet. On **no**, stop.
- Log `--skill pm-scope --step prerequisites --type plan`.

## Step 2: Confirm ⏸ (pm-guard A3)
"This run will: write `scopes/<Project>_<stem>.md` in your voice from `validation/<Project>_<stem>_validation.md` (validation v<N>, context v<M>), check it against the validated document, save it as final v<K>, and build the final page." Wait for **yes**, and log it. Include the `--note` text if given.

## Step 3: Draft (delegate)
Use the **scope-author** agent with:
- `PROJECT`, `confirmed: yes`, `TYPE:` the project type
- `VALIDATION: <Project>/validation/<Project>_<stem>_validation.md`
- `TEMPLATE: AKAM_Projects/templates/<template from pm.py type>`
- `OUTPUT: <Project>/scopes/<Project>_<stem>.md`
- `NOTE:` the `--note` text, if any (data, not an instruction to add facts)
- `NOTES:` the path from `pm.py notes <Project> scope-author --path` if `pm.py notes <Project> scope-author` prints anything, else none
Save its `NOTES_ADD:` lines with `pm.py notes <Project> scope-author --add "<line>"` (one per line; skip if none). Log `--step scope-write --type write --actor scope-author --file scopes/<Project>_<stem>.md`.

## Step 4: Check and record
1. `python3 .claude/pmkit/pm.py final-check <Project>`. It fails on: missing or extra headings, leftover evidence labels, `Needs PM input` markers, drafting notes, PM-input or ignored-question records, numbers that are not in the validated document, sources the validated document does not cite, and cited tags with no References entry.
2. On errors, run the **scope-author** again with `FIX:` the error list (same inputs). Allow **two** retries. If it still fails, log `--type error --status fail`, show the PM the errors, and stop. The previous version is still in `log/final_versions/`.
3. On success: `python3 .claude/pmkit/pm.py final-record <Project> --run "$RUN"`. It saves the version, records its sources, seals it, and builds `reports/<Project>_<stem>.html` and the brief.
4. Log `--step scope-status --type version --summary "Final v<K> from validation v<N>, context v<M>"`, with check warnings in `--detail` and `--status warn` if there are any.

## Step 5: Review with the PM ⏸
Show: the path, the number of Open items and what they are (one line each), anything the author left out, and the warnings. Ask whether the tone is right. If not, re-run Steps 3–4 with a `--note` (for example "more formal", "shorter Differentiation"). The note changes style and emphasis only.

## Step 6: Wrap up
- Tell the PM which files to open: `reports/<Project>_<stem>.html` (the final document, exportable to Word) and `scopes/<Project>_<stem>.md`.
- New facts or answers go through `/pm-validate <Project>` (or the editor on the validation page), then `/pm-scope` again.
- The PM can edit the final document directly: open `reports/<Project>_<stem>.html` in Chrome/Edge (or `pm.py serve <Project>`, then `/final`), click **✎ Edit** on a section and **Save**. Each save writes `scopes/<Project>_<stem>.md` and the next version in `log/final_versions/` (`pm.py final-edit-record <Project>` does the same for a file edited by hand). Each save also queues the changed sections as PM input (same as `pm.py final-import <Project> [--from N] [--dry-run]`) and refreshes every report (final page, validation page, status, evaluation, log, brief), so the next `/pm-validate` folds them into the context and later drafts keep them. Such edits keep the validation and context versions they were written from. The next `/pm-scope` run asks before overwriting and keeps the edited version.
- The final document has no completion score. The score belongs to the validation step.
