---
name: pm-validate
description: Step 1 of 2 in writing the project document. Validates the context against the fixed template of the project's type and writes the evidence-annotated validation document (<Project>/validation/<Project>_<stem>_validation.md): every question answered only where the latest context supports it, with source citations, evidence-strength labels, and explicit gaps. Produces the open-question report, section-completion log and score, an HTML view with a local editor where the PM answers or ignores questions, and refreshes /pm-evaluate. The final PM-voice document is written afterwards by /pm-scope. Usage - /pm-validate <Project> [--section <group name>]
argument-hint: <Project> [--section <group>]
---

# /pm-validate: Context → Validation Document + Open-Question Report

**Pipeline:** `/pm-research` → **`/pm-validate`** → `/pm-scope`. This step proves what the evidence supports and what is still open. It does **not** write the final document: `/pm-scope` rewrites the validated document in the PM's voice.

**Project type:** `python3 .claude/pmkit/pm.py type <Project>` returns `type`, `label`, `stem`, `template`, `guide` (the template-guide skill), `validation_document` (the output path of this step) and `final_document` (written later by /pm-scope) and `stage_default`. Use those values everywhere below; `<stem>` is `scope`, `idea` or `outcome`, and "the document" means the scope, idea brief or outcome proposal in its validation form. Legacy projects with no `project.json` are scope projects and behave exactly as before.
**Inputs:** the latest `context/<Project>_context_v<N>.md` (the **only** knowledge source), plus the fixed template of the type (`templates/product-scope-template.md`, `idea-template.md` or `outcome-proposal-template.md`), which never changes.
**Outputs** (shown with `<stem>`; scope projects: `scope`):
| File | What |
|---|---|
| `validation/<Project>_<stem>_validation.md` | the validation document; **the only file allowed in `validation/`** (`scopes/` is reserved for the final document) |
| `log/validation_runs.jsonl` | per-run, per-section, per-question status log (append-only) |
| `reports/<Project>_<stem>_validation_status.html` | interactive: open questions by section, plus a section-completion log across runs |
| `reports/<Project>_evaluation.html` | refreshed automatically (see /pm-evaluate) |
| `reports/<Project>_<stem>_validation.html` | the document as a page: section TOC with completion, open questions inline, export to Word (.doc → Save As .docx), HTML or PDF. Editable: open it as a file in Chrome/Edge (Save writes into the project folder after a one-time folder prompt) or through `pm.py serve`. Other browsers show it read-only |
| `log/validation_versions/<Project>_<stem>_validation_v<N>.md` | every document version (validation-writer runs and editor saves). Never edited |
| `log/pm_input_pending.jsonl` | PM answers (`kind: answer`) and section rewrites (`kind: section-edit`) saved in the editor that aren't in the context yet |

## Step 0: Run id + guard
`RUN=$(python3 .claude/pmkit/pm.py new-run scope)`, then `pm.py check <Project> --run "$RUN" --skill pm-validate` (this also records the guard result in `log/events.jsonl`). On failure, stop.

## Step 1: Prerequisites
- The type's template exists in `AKAM_Projects/templates/`. If it doesn't (for example a renamed or deleted template file), stop and tell the PM.
- `validation/` contains nothing except `<Project>_<stem>_validation.md`. If there are other files, **stop** and ask the PM to move them; don't delete anything. If the project still has the old layout (the document in `scopes/`, `log/scope_runs.jsonl`), stop and run `python3 .claude/pmkit/pm.py migrate <Project>` first.
- The latest context has evidence in §4. If every block says "No evidence yet", warn the PM and suggest `/pm-research <Project> --all` first. Continue only if the PM says so.
- Run `pm.py plan <Project> references`. If `to_read` isn't empty, warn that the context may be missing those files and suggest `/pm-research`. Don't block.
- **Pending PM input:** run `pm.py pm-queue <Project> --json`. If `pending > 0`, the PM saved answers in the scope editor that aren't in the context yet. Tell the PM how many, and plan to fold them in first (Step 2a), so the regenerated scope doesn't drop them.
- Log `--skill pm-validate --step prerequisites --type plan`.

## Step 2: Confirm ⏸ (pm-guard A3)
"This run will: write `validation/<Project>_<stem>_validation.md` from `context/<Project>_context_v<N>.md` and update the status and evaluation reports." Wait for **yes**, and log it. If PM input is pending, add: "First, fold <n> saved PM answers into `<Project>_context_v<N+1>.md`."

## Step 2a: Fold in saved PM answers (only if pending)
1. Use the **context-curator** (notes: Pass `NOTES:` (path from `pm.py notes <Project> context-curator --path`, only if `pm.py notes <Project> context-curator` prints anything) and afterwards save its `NOTES_ADD:` lines with `pm.py notes <Project> context-curator --add "<line>"`.) with `CURRENT_CONTEXT` = latest, `OUTPUT` = `pm.py next <Project> context`, and `PM_INPUT:` the `items` from `pm-queue --json` (each has `kind`, `id`, `question`, `answer`, `section`). They are PM decisions, tagged `[PM]`. For `kind: section-edit`, `answer` is the PM's full rewrite of that scope section: carry its new or changed facts into the matching §4 block, keep any [S#]/[M#]/[W#] citations it contains, and tag the rest `[PM]`; `answers_questions` lists the question IDs the PM marked answered by it. For `kind: ignore`, the PM ruled the question out as not applicable: the curator records it as a `[PM]` decision and the writer leaves it out of the open list and the score.
2. Verify with `pm.py check <Project>` (it must show the new version), then run `pm.py pm-queue <Project> --applied v<N+1>`.
3. Log `--step context-update --type version --status ok --summary "Context v<N+1> created from <n> saved PM answers" --file <new context>`.
4. Draft from this new version in Step 3.

## Step 3: Draft (delegate)
0. **Template check (before delegating).** Take `template` and `guide` from `pm.py type <Project>` and confirm both `templates/<template>` and `.claude/skills/<guide>/SKILL.md` exist. If either is missing, or the PM says a different template applies, do not guess: ask with AskUserQuestion which template to use (list the files in `templates/` and the `*-template-guide` skills that exist), record the answer as a `[PM]` item in the context (new version via context-curator) and in the log, and pass that choice as `TEMPLATE` and `GUIDE`. Only the chosen type's guide is loaded by the agent; the guides are not preloaded.
1. `python3 .claude/pmkit/pm.py questions <Project> --json > AKAM_Projects/<Project>/log/.validation_questions.json`. This is the question index for the project's template (stable IDs such as `WHY-1.1` for scope; for idea and outcome the ID prefixes come from the template's own group headings).
2. Use the **validation-writer** agent with:
   - `PROJECT`, `confirmed: yes`
   - `CONTEXT:` the latest context path
   - `TYPE:` the project type, and `GUIDE:` the guide skill name from `pm.py type` (scope-template-guide, idea-template-guide or outcome-template-guide)
   - `TEMPLATE: AKAM_Projects/templates/<template from pm.py type>`
   - `QUESTIONS: <Project>/log/.validation_questions.json`
   - `OUTPUT: <Project>/validation/<Project>_<stem>_validation.md`
   - `STATUS_OUTPUT: <Project>/log/.validation_status_pending.json`
   - `NOTES:` the path from `pm.py notes <Project> validation-writer --path` if `pm.py notes <Project> validation-writer` prints anything, else none
   - `SECTION:` only if `--section` was given. Valid values are the group headings of the template (scope: Why, Who, What, How, When; idea and outcome: the `# ` headings of their template; `pm.py questions <Project>` lists them). Reject anything else.
3. Save its `NOTES_ADD:` lines with `pm.py notes <Project> validation-writer --add "<line>"` (one per line; skip if none). Log `--step scope-write --type write --actor validation-writer --file validation/<Project>_<stem>_validation.md`.

## Step 4: Record status + build reports
```bash
python3 .claude/pmkit/pm.py validate-record <Project> --run "$RUN"
```
This validates the agent's status file against the question index, cross-checks each answered or partial question's evidence tags against the document and the context's source inventory, checks the sealed context, research and scope versions for edits, gaps or deletions (`pm.py verify`), seals the new versions (all findings go into `warnings`), appends to `log/validation_runs.jsonl`, saves the document as the next `log/validation_versions/<Project>_<stem>_validation_v<N>.md`, and rebuilds the status report, the evaluation, the document page (`reports/<Project>_<stem>_validation.html`) and the brief. Then:
- Delete `log/.validation_questions.json`.
- Log `--step scope-status --type evaluate --summary "Required <x>% · overall <y>% · <u> unanswered"`, putting any warnings (missing question IDs) in `--detail` with `--status warn`.

## Step 5: PM input ⏸ (closes the gaps)
- Show the **required-for-stage** unanswered and partial questions, grouped by section, with their IDs. Also point to `reports/<Project>_<stem>_validation_status.html`.
- Offer two ways to answer:
  - **In chat:** "Reply by ID, e.g. `WHY-1.1: …` (IDs come from the project's template). Say 'skip' to stop here." For each answer, log `--step pm-input --type decision --actor PM --summary "<ID>: <short answer>"`. Then run the **context-curator** with `PM_INPUT:` the answers. That creates context v<N+1>; log it. Repeat Steps 3–4 so the scope uses the new version.
  - **In the scope editor:** the PM opens `reports/<Project>_<stem>_validation.html` in **Chrome or Edge** (no server needed). Each section has **✎ Edit** (Markdown, with preview and "my edit answers this question" ticks) and each open question has an answer box and a **🚫 Ignore** button (the question leaves the open list and the score; queued as `kind: ignore`). **Save** asks once for the `<Project>` folder, refuses any other folder name, then writes only the changed sections: answers become `[PM]` bullets in a **PM input:** block (header answers fill the header table), *Needs PM input* markers are trimmed, the next `log/validation_versions/<Project>_<stem>_validation_v<N>.md` is saved, a `pm-edit` record goes to `log/validation_runs.jsonl`, changes are queued in `log/pm_input_pending.jsonl`, `pm-input`/`pm-edit`/`scope-edit` events are logged, and the scope, status, evaluation, log and brief pages are refreshed in place. If the scope changed on disk since the page loaded, Save stops and offers **Reload from folder**; drafts are kept in the browser. In other browsers, or if the PM prefers, start `python3 .claude/pmkit/pm.py serve <Project>` with `run_in_background` and give them the URL it prints (127.0.0.1 only); Save does the same through the server. Stop the server when the PM is done. All edit logic lives in `.claude/pmkit/html/validation_engine.js`.
- **Hybrid rule:** editor answers may reach the scope before the context, but they're always queued, and the next `/pm-validate` run folds them into a new context version first (Step 2a). The context stays the single source for every regenerated scope. Answers given in chat still go to the context first.

## Step 6: Evaluate + wrap up
- Follow `/pm-evaluate`'s summary step (the reports are already rebuilt). Report the required %, the change since the last run, and the top blockers.
- If this run folded in saved editor input (Step 2a), say so and tell the PM to refresh the open document page (browser refresh, or **↻ Reload from folder**) before downloading: **Export › Download Word/HTML** always exports the current scope file, so it now has the rewritten version.
- Tell the PM the next step: answer or ignore the open questions and re-run `/pm-validate`, **or**, when the document is good enough, run `/pm-scope <Project>`. 100% is not required: remaining gaps appear in the final document's *Open items* section.
- **Always ask** (AskUserQuestion, every run, whatever the score): "Run `/pm-scope <Project>` now?" with the options **Yes, run /pm-scope** and **No, stay in validation**. Show the required % and the open required questions in the question text. On yes, invoke the `pm-scope` skill (its own gate and confirmation still apply; if this run was started from `/pm-scope`'s validation gate, skip this question and return to the gate instead). On no, stop.
- Tell the PM which files to open: the document page (`reports/<Project>_<stem>_validation.html`, exportable to Word), the status report, and the evaluation. Mention that they can edit and save the scope by opening it in Chrome/Edge (or via `pm.py serve <Project>`). The Word export leaves out "Drafting notes" by default; remind them to remove those from the .md before sharing it.
