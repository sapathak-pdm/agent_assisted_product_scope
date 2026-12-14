#!/usr/bin/env python3
"""
pmkit: shared helper for the PM workspace skills. Run from anywhere:
    python3 .claude/pmkit/pm.py <command> ...

Project checks
  check <Project> [--init] [--run R [--skill S]]
                                        strict folder/name/context checks (JSON out, exit 1 on failure);
                                        with --run, also records a guard event in log/events.jsonl
  verify <Project> [--seal] [--accept]           integrity of versioned files (context, research, validation and final versions): gaps in
                                        numbering and files changed after they were sealed (log/versions.sha256.jsonl);
                                        --seal records hashes of new versions (validate-record does this automatically)
  latest <Project> <kind>               path of the latest version (kinds: context references market internet value)
  next <Project> <kind>                 path for the next version
Source tracking (lock files)
  plan <Project> references|value [--force] [--force-files "a.pdf,b.pdf"]
  lock-add <Project> references|value --file <name> --tag <S1> [--status Read]
  lock-web <Project> --mode market|internet --output <file> --focus "<text>" --sources <n>
Validation (evidence-annotated document, /pm-validate)
  questions [<Project>] [--json] [--type T]   question index parsed from the type's template in templates/
  validate-record <Project> --run <RUN>   validate log/.validation_status_pending.json, apply PM ignores, append to
                                        log/validation_runs.jsonl, snapshot log/validation_versions/<P>_<stem>_validation_v<N>.md,
                                        seal versions, rebuild reports
  serve <Project> [--port 8765] [--no-open]
                                        optional local editor server (127.0.0.1 only). Not needed in Chrome/Edge:
                                        reports/<P>_<stem>_validation.html opened as a file saves straight into the project folder.
                                        Either way: edit sections / answer or ignore gaps, Save = new validation version + status
                                        record + PM-input queue + refreshed reports (logic: html/validation_engine.js)
  pm-queue <Project> [--json] [--applied vN]
                                        list PM answers, section edits and ignored questions waiting to be folded into the next
                                        context version / mark them applied after the context-curator ran
  migrate <Project>                     one-time move from the old layout (document in scopes/, scope_* logs) to validation/
Final document (PM voice, /pm-scope)
  final-status <Project>                can the final step run? validation/context versions, hand edits, stale flags (JSON)
  final-check <Project>                 guard on scopes/<P>_<stem>.md against the validated document: headings, leftover evidence
                                        labels, new numbers, new or unlinked sources (exit 1 on errors)
  final-snapshot <Project>              save the current final document as a version (before overwriting a hand edit)
  final-edit-record <Project>           save the PM's edits to the final document as the next final version (no fact check; sources unchanged)
  final-import <Project> [--from N] [--dry-run]
                                        diff the hand-edited final (or saved version N) against the last generated final version and
                                        queue each changed section as a section-edit in log/pm_input_pending.jsonl (next /pm-validate folds it in)
  final-record <Project> --run <RUN>    final-check, then version, seal, log/final_runs.jsonl, rebuild the final page and brief
Agent notes (per-project memory, log/agent_notes_<agent>.md, max 30 lines, newest kept)
  notes <Project> <agent> [--add "text" ...] [--path]
                                        print the agent's notes (nothing if none); --add appends dated lines and drops the oldest
                                        beyond the cap; --path prints the file path. Agents read it; the main session writes it
Logging & reports
  new-run <tag>
  log <Project> --run R --skill S [--step X] --type T --status ok --summary "..." [--actor A] [--detail ..] [--file ..]
  build <Project> log|brief|validation-status|validation-doc|final-doc|evaluate|value|all
  hook-refresh                          (used by the PostToolUse hook; rebuilds the brief for any touched project)
"""
import argparse
import datetime as dt
import hashlib
import html as _html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]            # .../AKAM_Projects
KIT = Path(__file__).resolve().parent
TEMPLATES = ROOT / "templates"
SCOPE_HEADER_FIELDS = ["Target Release Date", "Aha Epic(s) Link", "Document Status", "Document Stage",
                       "Document Owner", "Product Manager", "Product Architect", "Engineering Manager", "Program Manager"]
# Project types. Every project has exactly one type (project.json); a project without project.json is a "scope"
# project (the original workspace behaviour). The "document" is the one file in scopes/: <P>_<stem>.md.
# groups=None means the groups are the template's own "# <Group>" headings (every "# " line after the title).
DOC_TYPES = {
    "scope": {"label": "Scope", "title": "Product Scope Document", "final_label": "Scope", "stem": "scope",
              "template": "product-scope-template.md", "context_template": "context-template.md",
              "guide": "scope-template-guide", "stage_default": "Product Brief",
              "stage_labels": {"PB": "Product Brief", "EC": "Execute Commit"},
              "groups": {"Why": "WHY", "Who": "WHO", "What": "WHAT", "How": "HOW", "When": "WHEN"},
              "header_fields": SCOPE_HEADER_FIELDS},
    "idea": {"label": "Idea Brief", "title": "Idea Brief", "final_label": "Idea", "stem": "idea",
             "template": "idea-template.md", "context_template": "context-template-idea.md",
             "guide": "idea-template-guide", "stage_default": "Idea",
             "stage_labels": {"PB": "Idea brief", "EC": "Idea brief"}, "groups": None, "header_fields": None},
    "outcome": {"label": "Outcome Proposal", "title": "Outcome Proposal", "final_label": "Outcome", "stem": "outcome",
                "template": "outcome-proposal-template.md", "context_template": "context-template-outcome.md",
                "guide": "outcome-template-guide", "stage_default": "Proposal",
                "stage_labels": {"PB": "Proposal", "EC": "Later stage"}, "groups": None, "header_fields": None},
}
DEFAULT_TYPE = "scope"
RESERVED = {".claude", "templates", "scopes", "validation", "log", "reports"}
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
TYPES = ["init", "guard", "plan", "read", "skip", "web", "write", "version", "lock",
         "review", "decision", "evaluate", "build", "error", "note"]
STATUSES = ["ok", "skipped", "pending", "warn", "fail"]
NON_SOURCES = {"_research.lock.md", "_value.lock.md", "sources.md", ".DS_Store"}


def now():
    return dt.datetime.now().isoformat(timespec="seconds")


def die(msg, code=1):
    print(msg, file=sys.stderr)
    sys.exit(code)


# ---------------------------------------------------------------- projects
def folder_names():
    return sorted(p.name for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith("."))


def type_file(project):
    return ROOT / project / "project.json"


def project_type(project):
    """'scope' | 'idea' | 'outcome'. No project.json = legacy scope project. Raises ValueError if the file is invalid."""
    f = type_file(project)
    if not f.exists():
        return DEFAULT_TYPE
    try:
        t = json.loads(f.read_text(encoding="utf-8")).get("type")
    except (json.JSONDecodeError, AttributeError) as e:
        raise ValueError(f"{project}/project.json is not valid JSON: {e}")
    if t not in DOC_TYPES:
        raise ValueError(f"{project}/project.json has unknown type '{t}' (use: {', '.join(DOC_TYPES)}).")
    return t


def doc_type(project):
    return DOC_TYPES[project_type(project)]


def set_project_type(project, t, force=False):
    if t not in DOC_TYPES:
        die(f"Unknown project type '{t}'. Use one of: {', '.join('--' + k for k in DOC_TYPES)}.")
    f = type_file(project)
    if f.exists() and not force:
        try:
            cur = project_type(project)
        except ValueError:
            cur = None
        if cur == t:
            return {"type": t, "changed": False}
        die(f"{project} is already a '{cur}' project. Its type cannot change after init (use --force only to repair a bad project.json).")
    if not f.exists() and not force and project_type(project) != t and (
            validation_path_for(project, "scope").exists() or (ROOT / project / "log" / "validation_runs.jsonl").exists()):
        die(f"{project} already has a scope document/runs, so it is a 'scope' project.")
    f.write_text(json.dumps({"type": t, "created": now()}, indent=2) + "\n", encoding="utf-8")
    return {"type": t, "changed": True}


def validation_path_for(project, t):
    return ROOT / project / "validation" / f"{project}_{DOC_TYPES[t]['stem']}_validation.md"


def final_path_for(project, t):
    """The final PM-voice document written by /pm-scope. scopes/ holds exactly this one file."""
    return ROOT / project / "scopes" / f"{project}_{DOC_TYPES[t]['stem']}.md"


def final_path(project):
    return final_path_for(project, project_type(project))


def doc_cfg(project):
    """Per-type config sent to the HTML pages and validation_engine.js (the pages hold no type-specific text)."""
    t = project_type(project)
    c = DOC_TYPES[t]
    return {"type": t, "label": c["label"], "title": c["title"], "final_label": c["final_label"], "stem": c["stem"], "stage_labels": c["stage_labels"],
            "stage_default": c["stage_default"], "groups": groups_for(t), "command": "/pm-validate"}


def kind_spec(project, kind):
    p = ROOT / project
    return {
        "context": (p / "context", f"{project}_context", ".md"),
        "references": (p / "research", "references_research", ".md"),
        "market": (p / "research", "market_research", ".md"),
        "internet": (p / "research", "internet_research", ".md"),
        "value": (p / "research", "value_summary", ".json"),
        "value-html": (p / "reports", f"{project}_value", ".html"),
        "val-ver": (p / "log" / "validation_versions", f"{project}_{doc_type(project)['stem']}_validation", ".md"),
        "final-ver": (p / "log" / "final_versions", f"{project}_{doc_type(project)['stem']}", ".md"),
    }[kind]


def versions(project, kind):
    folder, stem, ext = kind_spec(project, kind)
    out = []
    folders = [folder] + ([folder.parent] if kind == "context" else [])   # legacy layout: context files in the project root
    rx = re.compile(re.escape(stem) + r"_v(\d+)" + re.escape(ext) + "$")
    for folder in folders:
        if not folder.is_dir():
            continue
        for f in folder.iterdir():
            m = rx.match(f.name)
            if m:
                out.append((int(m.group(1)), f))
    return sorted(out)


def latest(project, kind):
    v = versions(project, kind)
    return v[-1] if v else (0, None)


def next_path(project, kind):
    folder, stem, ext = kind_spec(project, kind)
    n = latest(project, kind)[0] + 1
    return n, folder / f"{stem}_v{n}{ext}"


def check_project(name, init=False):
    res = {"ok": False, "project": name, "errors": [], "similar": []}
    if not NAME_RE.match(name or ""):
        res["errors"].append("Invalid name: use letters, digits, '_' or '-' only (no spaces), starting with a letter or digit.")
    if name in RESERVED:
        res["errors"].append(f"'{name}' is a reserved folder, not a project.")
    names = folder_names()
    if name not in names:   # exact, case-sensitive (macOS paths are case-insensitive)
        res["errors"].append(f"No folder named exactly '{name}' under AKAM_Projects/.")
        low = name.lower().replace("-", "_")
        res["similar"] = [n for n in names if n not in RESERVED and
                          (n.lower().replace("-", "_") == low or low in n.lower() or n.lower() in low)]
    if res["errors"]:
        return res
    d = ROOT / name
    try:
        res["type"] = project_type(name)
        res["type_declared"] = type_file(name).exists()
    except ValueError as e:
        res["errors"].append(str(e))
        return res
    if not init and not (d / "references").is_dir():   # /pm-init creates references/ itself
        res["errors"].append("Missing references/ folder.")
    n, ctx = latest(name, "context")
    res["context"] = str(ctx.relative_to(ROOT)) if ctx else None
    res["context_version"] = f"v{n}" if ctx else None
    if not init:
        if not ctx:
            res["errors"].append(f"No context/{name}_context_v<N>.md found. Run /pm-init {name}.")
        else:
            text = ctx.read_text(encoding="utf-8")
            first = text.splitlines()[0].strip() if text else ""
            if first != f"# PROJECT CONTEXT: {name}":
                res["errors"].append(f"Context line 1 is '{first}', expected '# PROJECT CONTEXT: {name}'.")
            if not re.search(r"^\|\s*Project folder\s*\|\s*" + re.escape(name) + r"\s*\|", text, re.M):
                res["errors"].append(f"Context Snapshot 'Project folder' field is not '{name}'.")
    res["ok"] = not res["errors"]
    return res


def require(name):
    r = check_project(name)
    if not r["ok"]:
        die("PROJECT CHECK FAILED: " + "; ".join(r["errors"]))
    return ROOT / name


# ---------------------------------------------------------------- lock files
LOCKS = {
    "references": ("references", "_research.lock.md"),
    "value": ("value", "_value.lock.md"),
}
LOCK_HEADER = """# {title}: {project}
<!-- Maintained by pmkit (.claude/pmkit/pm.py). Records which source files were read and when.
     Files listed as Read are NOT re-read unless you use --force. Do not edit sizes or dates by hand. -->

## Files
| File | Size (bytes) | Modified | Read on | Tag | Status |
|---|---|---|---|---|---|
"""
WEB_HEADER = """
## Web research runs
| Mode | Run on | Output | Focus | Sources |
|---|---|---|---|---|
"""


def lock_path(project, which):
    sub, fname = LOCKS[which]
    return ROOT / project / sub / fname


def ensure_lock(project, which):
    lp = lock_path(project, which)
    lp.parent.mkdir(exist_ok=True)
    if not lp.exists():
        title = "Research lock" if which == "references" else "Value lock"
        lp.write_text(LOCK_HEADER.format(title=title, project=project) +
                      (WEB_HEADER if which == "references" else ""), encoding="utf-8")
    return lp


def md_table_rows(text, header_start):
    """Rows of the first markdown table whose header starts with header_start."""
    rows, on = [], False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("| " + header_start) or s.startswith("|" + header_start):
            on = True
            continue
        if on:
            if s.startswith("|---") or s.startswith("| ---"):
                continue
            if s.startswith("|"):
                rows.append([c.strip() for c in s.strip("|").split("|")])
            else:
                break
    return rows


def lock_files(project, which):
    lp = ensure_lock(project, which)
    rows = md_table_rows(lp.read_text(encoding="utf-8"), "File |")
    return {r[0]: {"size": r[1], "mtime": r[2], "read_on": r[3], "tag": r[4], "status": r[5]}
            for r in rows if len(r) >= 6}


def file_stat(path):
    st = path.stat()
    return str(st.st_size), dt.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M")


def plan(project, which, force=False, force_files=None):
    d = ROOT / project / LOCKS[which][0]
    d.mkdir(exist_ok=True)
    locked = lock_files(project, which)
    disk = {f.name: f for f in sorted(d.iterdir()) if f.is_file() and f.name not in NON_SOURCES and not f.name.startswith(".")}
    force_files = set(force_files or [])
    out = {"project": project, "source": which, "new": [], "unchanged": [], "changed": [],
           "removed": [], "forced": [], "urls_new": [], "to_read": []}
    unknown = force_files - set(disk)
    if unknown:
        out["errors"] = [f"--force file not found: {u}" for u in sorted(unknown)]
    for name, f in disk.items():
        size, mtime = file_stat(f)
        row = locked.get(name)
        if force or name in force_files:
            out["forced"].append(name)
        elif not row or not row["status"].startswith(("Read", "Unreadable")):
            out["new"].append(name)
        elif row["size"] != size or row["mtime"] != mtime:
            out["changed"].append(name)
        else:
            out["unchanged"].append(name)
    out["removed"] = [n for n in locked if n not in disk and not n.startswith("http") and locked[n]["status"] != "Removed"]
    if which == "references":
        src = d / "sources.md"
        if src.exists():
            urls = []                                      # any URL on any line: bare, numbered ("1. https://…") or markdown "[t](https://…)"
            for line in src.read_text(encoding="utf-8").splitlines():
                for u in re.findall(r"https?://[^\s<>\])\"']+", line):
                    u = u.rstrip(".,;:")
                    if u not in urls:
                        urls.append(u)
            out["urls_new"] = [u for u in urls if force or u not in locked]
    out["to_read"] = out["new"] + out["forced"] + out["urls_new"]
    return out


def lock_add(project, which, fname, tag, status):
    lp = ensure_lock(project, which)
    text = lp.read_text(encoding="utf-8")
    src = ROOT / project / LOCKS[which][0] / fname
    if fname.startswith("http"):
        size, mtime = "-", "-"
    elif src.exists():
        size, mtime = file_stat(src)
    else:
        size, mtime = "-", "-"
    row = f"| {fname} | {size} | {mtime} | {dt.date.today().isoformat()} | {tag} | {status} |"
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.strip().startswith(f"| {fname} |"):
            lines[i] = row
            break
    else:
        # insert after the last row of the Files table
        idx = next(i for i, l in enumerate(lines) if l.strip().startswith("| File |"))
        j = idx + 2
        while j < len(lines) and lines[j].strip().startswith("|"):
            j += 1
        lines.insert(j, row)
    lp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return row


def lock_web(project, mode, output, focus, sources):
    lp = ensure_lock(project, "references")
    text = lp.read_text(encoding="utf-8").rstrip("\n")
    if "## Web research runs" not in text:
        text += "\n" + WEB_HEADER.rstrip("\n")
    text += f"\n| {mode} | {now().replace('T', ' ')} | {output} | {focus.replace('|', '/')} | {sources} |"
    lp.write_text(text + "\n", encoding="utf-8")


# ---------------------------------------------------------------- template questions
def template_text(t):
    p = TEMPLATES / DOC_TYPES[t]["template"]
    if not p.exists():
        die(f"Template missing for type '{t}': templates/{DOC_TYPES[t]['template']}")
    return re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)


def groups_for(t):
    """{group name: ID prefix}. Scope: fixed. Others: every '# ' heading after the title line, prefix = its letters (max 5, unique)."""
    if DOC_TYPES[t]["groups"]:
        return dict(DOC_TYPES[t]["groups"])
    p = TEMPLATES / DOC_TYPES[t]["template"]
    if not p.exists():
        return {}
    out, used, seen_title = {}, set(), False
    for line in template_text(t).splitlines():
        m = re.match(r"^# (.+?)\s*$", line)
        if not m:
            continue
        if not seen_title:
            seen_title = True
            continue
        base = (re.sub(r"[^A-Z]", "", m.group(1).upper()) or "SEC")[:5]
        pre, n = base, 1
        while pre in used:   # letters only (the editor's marker regex expects [A-Z]+-n.n)
            n += 1
            pre = base[:4] + chr(ord("A") + n - 1 if n <= 26 else ord("Z"))
        used.add(pre)
        out[m.group(1)] = pre
    return out


def header_fields_for(t):
    """Document header fields = first column of the template's first table (scope: the fixed 9 fields)."""
    if DOC_TYPES[t]["header_fields"]:
        return list(DOC_TYPES[t]["header_fields"])
    rows = md_table_rows(template_text(t), "Field |") or md_table_rows(template_text(t), "Field|")
    return [r[0].strip("* ") for r in rows if r and r[0].strip("* ")]


def questions(t=DEFAULT_TYPE):
    GROUPS = groups_for(t)
    text = template_text(t)
    hf = header_fields_for(t)
    sections = ([{"id": "HDR-1", "group": "Header", "name": "Document header", "stage": "PB",
                  "questions": [{"id": f"HDR-1.{i+1}", "text": f"{f}?"} for i, f in enumerate(hf)]}] if hf else [])
    group, counters, cur, seen_title = None, {}, None, False
    for line in text.splitlines():
        m1 = re.match(r"^# (.+?)\s*$", line)
        m2 = re.match(r"^## (.+?)\s*$", line)
        if m1 and not seen_title and m1.group(1) not in GROUPS:
            seen_title = True
            continue
        if m1 and m1.group(1) in GROUPS:
            seen_title = True
            group = m1.group(1)
            continue
        if m2 and group:
            counters[group] = counters.get(group, 0) + 1
            cur = {"id": f"{GROUPS[group]}-{counters[group]}", "group": group, "name": m2.group(1),
                   "stage": "PB", "questions": []}
            sections.append(cur)
            continue
        s = line.strip()
        if cur is not None and s.startswith("*") and s.endswith("*") and len(s) > 2:
            body = s.strip("*").strip()
            tag = re.match(r"^\[([^\]]+)\]\s*", body)
            if tag:
                cur["stage"] = "EC" if tag.group(1).startswith("EC") else "PB"
                body = body[tag.end():]
            for sent in re.split(r"(?<=[?.])\s+(?=[A-Z(])", body):
                sent = sent.strip()
                if not sent or sent.startswith(("(See", "Can be written")) or "http" in sent:
                    continue
                cur["questions"].append({"id": f"{cur['id']}.{len(cur['questions'])+1}", "text": sent})
    return sections


# ---------------------------------------------------------------- logging
def events_path(project):
    return ROOT / project / "log" / "events.jsonl"


def read_jsonl(path):
    out = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return out


def append_jsonl(path, obj):
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- integrity: sealed versions + status cross-check
SEAL_KINDS = ["context", "references", "market", "internet", "value", "val-ver", "final-ver"]


def _file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def seal_path(project):
    return ROOT / project / "log" / "versions.sha256.jsonl"


def verify_versions(project, seal=False, accept=False):
    """Detect overwritten or missing versioned files. Every context, research and scope version is hashed once
    (sealed); a later change to a sealed file, a deleted file, or a gap in the numbering is reported.
    Versions are never edited by design, so any difference is a real finding. seal=True records new versions."""
    sealed = {}
    for r in read_jsonl(seal_path(project)):       # first seal wins (the original content), unless a later one was accepted
        if r["file"] not in sealed or r.get("accepted"):
            sealed[r["file"]] = r
    issues, new = [], []
    for kind in SEAL_KINDS:
        try:
            vs = versions(project, kind)
        except KeyError:
            continue
        nums = [n for n, _ in vs]
        for missing in sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []:
            issues.append({"kind": kind, "issue": "gap", "detail": f"{kind} v{missing} is missing from the numbering"})
        for n, f in vs:
            rel_f = str(f.relative_to(ROOT / project))
            h = _file_sha(f)
            if rel_f in sealed:
                if sealed[rel_f]["sha256"] != h:
                    issues.append({"kind": kind, "issue": "modified", "file": rel_f,
                                   "detail": f"{rel_f} changed after it was sealed on {sealed[rel_f]['ts']}"})
            else:
                new.append({"ts": now(), "file": rel_f, "kind": kind, "version": n, "sha256": h})
    for rel_f, r in sealed.items():
        if not (ROOT / project / rel_f).exists():
            issues.append({"kind": r.get("kind"), "issue": "deleted", "file": rel_f, "detail": f"{rel_f} was sealed but no longer exists"})
    if seal:
        for r in new:
            append_jsonl(seal_path(project), r)
    if accept:                                      # PM decided the change is fine: record the current content as the new seal
        for i in [i for i in issues if i["issue"] == "modified"]:
            f = ROOT / project / i["file"]
            append_jsonl(seal_path(project), {"ts": now(), "file": i["file"], "kind": i["kind"], "sha256": _file_sha(f), "accepted": True})
        issues = [i for i in issues if i["issue"] != "modified"]
    return {"ok": not issues, "sealed": len(sealed) + (len(new) if seal else 0), "unsealed": 0 if seal else len(new), "issues": issues}


def cross_check_status(project, rec):
    """Cheap second opinion on the scope-writer's self-reported statuses. Never changes a status; returns warnings.
    - an answered/partial question with no evidence tag
    - an evidence tag ([S#] [M#] [W#] [V#]) that the document does not cite
    - an evidence tag that is not in the context's source inventory
    """
    sp = validation_path(project)
    doc = sp.read_text(encoding="utf-8") if sp.exists() else ""
    cited = set(re.findall(r"\[([SMWV]\d+)\]", doc))
    n, ctx = latest(project, "context")
    inv = set(re.findall(r"^\|\s*([SMWV]\d+)\s*\|", ctx.read_text(encoding="utf-8"), re.M)) if ctx else set()
    out = []
    for sec in rec["sections"]:
        for q in sec["questions"]:
            if q["status"] in ("unanswered", IGNORED):
                continue
            ev = [e for e in q.get("evidence", []) if e]
            if not ev:
                out.append(f"{q['id']} is {q['status']} but lists no evidence")
            for e in ev:
                if re.fullmatch(r"[SMWV]\d+", e):
                    if e not in cited:
                        out.append(f"{q['id']} cites {e} as evidence, but the document does not cite [{e}]")
                    if inv and e not in inv:
                        out.append(f"{q['id']} cites {e}, which is not in the context source inventory")
    return out


# ---------------------------------------------------------------- scope scoring
SCORE = {"answered": 1.0, "partial": 0.5, "unanswered": 0.0}
IGNORED = "ignored"        # PM decided the question does not apply: kept in the record, left out of every percentage
VALID_STATUS = list(SCORE) + [IGNORED]


def score_run(rec):
    secs, stage = rec["sections"], ("EC" if "EC" in (rec.get("stage") or "") else "PB")
    def pct(qs):
        live = [q for q in qs if q["status"] != IGNORED]
        if not live:
            return 100 if qs else 0
        return round(100 * sum(SCORE.get(q["status"], 0) for q in live) / len(live))
    for s in secs:
        s["pct"] = pct(s["questions"])
        s["required"] = (s["stage"] == "PB") or stage == "EC"
        s["state"] = "complete" if s["pct"] == 100 else ("partial" if s["pct"] > 0 else "missing")
    allq = [q for s in secs for q in s["questions"]]
    reqq = [q for s in secs if s["required"] for q in s["questions"]]
    groups = {}
    for s in secs:
        groups.setdefault(s["group"], []).extend(s["questions"])
    rec["summary"] = {
        "stage": stage,
        "required_pct": pct(reqq), "overall_pct": pct(allq),
        "groups": {g: pct(qs) for g, qs in groups.items()},
        "counts": {k: sum(1 for q in allq if q["status"] == k) for k in VALID_STATUS},
        "required_counts": {k: sum(1 for q in reqq if q["status"] == k) for k in VALID_STATUS},
        "total": sum(1 for q in allq if q["status"] != IGNORED), "required_total": sum(1 for q in reqq if q["status"] != IGNORED),
    }
    return rec


def ignored_ids(project):
    """Question IDs the PM ignored in the scope editor (queued or already folded into a context version)."""
    d = ROOT / project / "log"
    return {r["id"] for f in ("pm_input_pending.jsonl", "pm_input_applied.jsonl") for r in read_jsonl(d / f) if r.get("kind") == "ignore"}


def validate_record(project, run):
    d = require(project)
    pend = d / "log" / ".validation_status_pending.json"
    if not pend.exists():
        die(f"No {pend.relative_to(ROOT)} to record (scope-writer must write it).")
    data = json.loads(pend.read_text(encoding="utf-8"))
    given = {q["id"]: q for q in data.get("questions", [])}
    secs, unknown = questions(project_type(project)), set(given)
    for s in secs:
        for q in s["questions"]:
            g = given.get(q["id"], {})
            unknown.discard(q["id"])
            st = g.get("status", "unanswered")
            q.update({"status": st if st in VALID_STATUS else "unanswered",
                      "evidence": g.get("evidence", []), "note": g.get("note", "")})
    ign = ignored_ids(project)         # PM decisions made in the editor win over whatever the writer reported
    for s in secs:
        for q in s["questions"]:
            if q["id"] in ign:
                q.update({"status": IGNORED, "evidence": ["PM"], "note": "Ignored by PM (not applicable)"})
    rec = {"ts": now(), "run": run, "context_version": data.get("context_version"),
           "stage": data.get("stage", doc_type(project)["stage_default"]),
           "doc_type": project_type(project),
           "scope_file": f"validation/{project}_{doc_type(project)['stem']}_validation.md", "sections": secs,
           "warnings": [f"unknown question id: {u}" for u in sorted(unknown)] +
                       [f"missing status for {q['id']}" for s in secs for q in s["questions"] if q["id"] not in given]}
    rec["scope_version"] = snapshot_validation(project)
    score_run(rec)
    rec["warnings"] += cross_check_status(project, rec)
    integ = verify_versions(project, seal=False)
    rec["warnings"] += [i["detail"] for i in integ["issues"]]
    if not integ["issues"]:                         # never seal over a problem: keep the evidence of what changed
        verify_versions(project, seal=True)
    append_jsonl(d / "log" / "validation_runs.jsonl", rec)
    pend.unlink()
    return rec


# ---------------------------------------------------------------- context parsing (for the brief)
def md_section(text, number):
    m = re.search(r"^## " + str(number) + r"\..*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def bullets(block):
    return [re.sub(r"^[-*]\s+", "", l.strip()) for l in block.splitlines()
            if re.match(r"^\s*[-*]\s+\S", l) and not l.strip().startswith("<!--")]


# ---------------------------------------------------------------- HTML building
def render_str(template, title, data):
    base = (KIT / "html" / "base.css").read_text(encoding="utf-8")
    html = (KIT / "html" / template).read_text(encoding="utf-8")
    if "/*__SCOPE_ENGINE__*/" in html:
        html = html.replace("/*__SCOPE_ENGINE__*/", (KIT / "html" / "validation_engine.js").read_text(encoding="utf-8"))
    # "<" is escaped so no data (e.g. HTML comments in the scope markdown) can end or confuse the <script> block
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return html.replace("/*__BASE_CSS__*/", base).replace("__TITLE__", _html.escape(title)).replace("__DATA_JSON__", payload)


def render(template, title, data, out):
    out.parent.mkdir(exist_ok=True)
    out.write_text(render_str(template, title, data), encoding="utf-8")
    return out


def rel(project, path):
    return str(Path(path).resolve().relative_to((ROOT / project).resolve()))


# Skills were renamed project-* -> pm-*. Old events stay untouched on disk; only the display name is mapped.
# project-scope was the evidence step before the validate/scope split, so it maps to pm-validate.
SKILL_ALIAS = {"project-scope": "pm-validate", **{f"project-{n}": f"pm-{n}" for n in
               ("init", "research", "validate", "evaluate", "value", "log", "brief", "guard")}}


def read_events(project):
    ev = read_jsonl(events_path(project))
    for e in ev:
        sk = e.get("skill")
        if sk in SKILL_ALIAS:
            e["skill"] = SKILL_ALIAS[sk]
    return ev


def build_log(project):
    d = ROOT / project
    ev = read_events(project)
    return render("log.html", f"{project} · Activity Log",
                  {"project": project, "generated": now(), "events": ev},
                  d / "log" / f"{project}_log.html")


def validation_runs(project):
    return [score_run(r) for r in read_jsonl(ROOT / project / "log" / "validation_runs.jsonl")]


def build_validation_status(project):
    d = ROOT / project
    runs = validation_runs(project)
    t = project_type(project)
    return render("validation_status.html", f"{project} · {DOC_TYPES[t]['label']} Status",
                  {"project": project, "doc": doc_cfg(project), "generated": now(), "runs": runs,
                   "template_sections": questions(t)},
                  d / "reports" / f"{project}_{DOC_TYPES[t]['stem']}_validation_status.html")


def build_evaluate(project):
    d = ROOT / project
    runs = validation_runs(project)
    slim = [{"ts": r["ts"], "run": r["run"], "context_version": r.get("context_version"),
             "summary": r["summary"],
             "sections": [{"id": s["id"], "group": s["group"], "name": s["name"], "stage": s["stage"],
                           "pct": s["pct"], "required": s["required"], "state": s["state"],
                           "open": [q["text"] for q in s["questions"] if q["status"] != "answered"]}
                          for s in r["sections"]]} for r in runs]
    return render("evaluate.html", f"{project} · {doc_type(project)['label']} Evaluation",
                  {"project": project, "doc": doc_cfg(project), "generated": now(), "runs": slim},
                  d / "reports" / f"{project}_evaluation.html")


def build_value(project):
    d = ROOT / project
    n, src = latest(project, "value")
    if not src:
        die("No research/value_summary_v<N>.json yet. Run /pm-value first.")
    data = json.loads(src.read_text(encoding="utf-8"))
    data.update({"project": project, "version": f"v{n}", "generated": now(),
                 "history": [f"{project}_value_v{i}.html" for i, _ in versions(project, "value")]})
    folder, stem, ext = kind_spec(project, "value-html")
    return render("value.html", f"{project} · Value Summary v{n}", data, folder / f"{stem}_v{n}{ext}")


def build_brief(project):
    d = ROOT / project
    ctxn, ctx = latest(project, "context")
    text = ctx.read_text(encoding="utf-8") if ctx else ""
    snap = {r[0]: r[1] for r in md_table_rows(md_section(text, 1), "Field |") if len(r) >= 2} if text else {}
    files = []
    for f in sorted(d.rglob("*")):
        if f.is_file() and f.name != ".DS_Store" and "/." not in str(f.relative_to(d)):
            files.append({"path": str(f.relative_to(d)), "size": f.stat().st_size,
                          "mtime": dt.datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m-%d %H:%M")})
    research = {}
    for k in ["references", "market", "internet", "value"]:
        research[k] = [{"v": f"v{i}", "path": rel(project, p)} for i, p in versions(project, k)]
    refplan = plan(project, "references") if (d / "references").is_dir() else {}
    valplan = plan(project, "value") if (d / "value").is_dir() else {}
    runs = validation_runs(project)
    last_scope = runs[-1]["summary"] if runs else None
    ev = read_events(project)
    stem = doc_type(project)["stem"]
    data = {
        "project": project, "generated": now(),
        "context": {"version": f"v{ctxn}" if ctx else None, "path": rel(project, ctx) if ctx else None,
                    "history": [{"v": f"v{i}", "path": rel(project, p)} for i, p in versions(project, "context")],
                    "snapshot": snap,
                    "key_facts": bullets(md_section(text, 2))[:10],
                    "decisions": bullets(md_section(text, 3))[:10],
                    "open_questions": bullets(md_section(text, 5))[:12]},
        "research": research,
        "references": {"locked": lock_files(project, "references") if (d / "references").is_dir() else {},
                       "plan": refplan},
        "value": {"plan": valplan,
                  "reports": [{"v": f"v{i}", "path": f"reports/{project}_value_v{i}.html"} for i, _ in versions(project, "value")]},
        "doc": doc_cfg(project),
        "scope": {"exists": validation_path(project).exists(),
                  "path": f"validation/{project}_{stem}_validation.md", "summary": last_scope, "runs": len(runs),
                  "status_html": f"reports/{project}_{stem}_validation_status.html",
                  "doc_html": f"reports/{project}_{stem}_validation.html",
                  "version": latest(project, "val-ver")[0] or None,
                  "pending_pm_inputs": len(read_jsonl(d / "log" / "pm_input_pending.jsonl")),
                  "evaluation_html": f"reports/{project}_evaluation.html"},
        "final": {**final_status(project), "path": f"scopes/{project}_{stem}.md", "html": f"reports/{project}_{stem}.html"},
        "log": {"html": f"log/{project}_log.html", "count": len(ev), "recent": ev[-12:][::-1]},
        "files": files,
    }
    return render("brief.html", f"{project} · Project Brief", data, d / "reports" / f"{project}_brief.html")


# ---------------------------------------------------------------- scope document: HTML view, editor, versions
MAX_SCOPE_BYTES = 2_000_000
MAX_RECORDS = 500


class ScopeConflict(Exception):
    pass


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def validation_path(project):
    return validation_path_for(project, project_type(project))


def snapshot_validation(project):
    """Save the current scope as the next log/validation_versions/<P>_<stem>_validation_v<N>.md unless unchanged. Returns N."""
    sp = validation_path(project)
    if not sp.exists():
        return None
    text = sp.read_text(encoding="utf-8")
    n, p = latest(project, "val-ver")
    if p and p.read_text(encoding="utf-8") == text:
        return n
    n, newp = next_path(project, "val-ver")
    newp.parent.mkdir(parents=True, exist_ok=True)
    newp.write_text(text, encoding="utf-8")
    return n


def validation_doc_state(project, live=None):
    """Data for reports/<P>_scope.html. The page parses, renders and edits the raw markdown itself
    with html/validation_engine.js (the single implementation of scope edits)."""
    d = ROOT / project
    sp = validation_path(project)
    text = sp.read_text(encoding="utf-8") if sp.exists() else ""
    if text and not versions(project, "val-ver"):
        snapshot_validation(project)
    vn, vp = latest(project, "val-ver")
    runs = validation_runs(project)
    last = runs[-1] if runs else None
    return {
        "project": project, "doc": doc_cfg(project), "generated": now(), "exists": bool(text), "hash": sha(text) if text else None, "md": text,
        "scope_version": vn or None, "in_sync": bool(vp) and vp.read_text(encoding="utf-8") == text,
        "context_version": last.get("context_version") if last else None,
        "run": last["run"] if last else None, "summary": last["summary"] if last else None, "last_run": last,
        "pending_pm_inputs": len(read_jsonl(d / "log" / "pm_input_pending.jsonl")), "live": live,
        "links": {"status": f"reports/{project}_{doc_type(project)['stem']}_validation_status.html", "evaluation": f"reports/{project}_evaluation.html",
                  "brief": f"reports/{project}_brief.html"},
    }


def build_validation_doc(project):
    d = ROOT / project
    if not validation_path(project).exists():
        die(f"No validation/{project}_{doc_type(project)['stem']}_validation.md yet. Run /pm-validate {project} first.")
    st = validation_doc_state(project)
    return render("validation_doc.html", f"{project} · {doc_type(project)['title']}", st,
                  d / "reports" / f"{project}_{doc_type(project)['stem']}_validation.html")


def commit_edit(project, payload):
    """Write one Save from the scope editor in server mode. The page computes the change with validation_engine.js
    (new scope text, status record, PM-input queue items, log events); this checks it against the files on
    disk, writes the next scope version, appends the records, and rebuilds every report."""
    d = require(project)
    sp = validation_path(project)
    if not sp.exists():
        raise ValueError("No document yet.")
    text = sp.read_text(encoding="utf-8")
    if sha(text) != payload.get("base_hash"):
        raise ScopeConflict("The scope changed on disk since this page loaded. Reload to get the latest version; your drafts are kept.")
    raw_runs = read_jsonl(d / "log" / "validation_runs.jsonl")
    if not raw_runs:
        raise ValueError("No scope run recorded yet.")
    new_text, rec = payload.get("scope_md"), payload.get("run")
    pending, events = payload.get("pending") or [], payload.get("events") or []
    if not isinstance(new_text, str) or not new_text.strip() or len(new_text.encode("utf-8")) > MAX_SCOPE_BYTES:
        raise ValueError("Invalid scope text.")
    if new_text == text:
        raise ValueError("No changes to save.")
    if not isinstance(rec, dict) or rec.get("base_run") != raw_runs[-1]["run"]:
        raise ScopeConflict("The scope status changed since this page loaded. Reload to get the latest version; your drafts are kept.")
    if payload.get("version") != latest(project, "val-ver")[0] + 1:
        raise ScopeConflict("A newer scope version was saved since this page loaded. Reload; your drafts are kept.")
    try:
        ids = [(s["id"], [q["id"] for q in s["questions"]]) for s in rec["sections"]]
        ok = ids == [(s["id"], [q["id"] for q in s["questions"]]) for s in raw_runs[-1]["sections"]] and \
            all(q.get("status") in VALID_STATUS for s in rec["sections"] for q in s["questions"])
    except (KeyError, TypeError, AttributeError):
        ok = False
    if not ok:
        raise ValueError("Invalid status record.")
    for lst in (pending, events):
        if not isinstance(lst, list) or len(lst) > MAX_RECORDS or not all(isinstance(x, dict) for x in lst):
            raise ValueError("Invalid log records.")
    tmp = sp.with_suffix(".md.tmp")
    tmp.write_text(new_text.replace("\r\n", "\n"), encoding="utf-8")
    tmp.replace(sp)
    vn = snapshot_validation(project)
    rec.update({"scope_version": vn, "source": "pm-edit"})
    score_run(rec)
    append_jsonl(d / "log" / "validation_runs.jsonl", rec)
    for it in pending:
        it["scope_version"] = vn
        append_jsonl(d / "log" / "pm_input_pending.jsonl", it)
    for ev in events:
        ev.update({"skill": "pm-validate", "actor": "PM"})
        append_jsonl(events_path(project), ev)
    build_log(project); build_validation_status(project); build_evaluate(project); build_validation_doc(project); build_brief(project)
    return {"scope_version": vn, "run": rec.get("run"), "summary": rec["summary"]}


def pm_queue(project, applied_context=None):
    d = require(project)
    pend = d / "log" / "pm_input_pending.jsonl"
    items = read_jsonl(pend)
    if applied_context:
        for it in items:
            it.update({"applied_ts": now(), "applied_context": applied_context})
            append_jsonl(d / "log" / "pm_input_applied.jsonl", it)
        if pend.exists():
            pend.unlink()
        build_validation_doc(project) if validation_path(project).exists() else None
    return items


def serve(project, port=8765, open_browser=True):
    import secrets
    import threading
    import webbrowser
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from urllib.parse import urlparse
    d = require(project)
    if not validation_path(project).exists():
        die(f"No validation/{project}_{doc_type(project)['stem']}_validation.md yet. Run /pm-validate {project} first.")
    stem = doc_type(project)["stem"]
    token, lock, cfg = secrets.token_urlsafe(24), threading.Lock(), {}
    readonly = {f"/reports/{project}_{stem}_validation_status.html": d / "reports" / f"{project}_{stem}_validation_status.html",
                f"/reports/{project}_evaluation.html": d / "reports" / f"{project}_evaluation.html",
                f"/reports/{project}_brief.html": d / "reports" / f"{project}_brief.html"}

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype="application/json"):
            b = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            for k, v in [("Content-Type", f"{ctype}; charset=utf-8"), ("Content-Length", str(len(b))),
                         ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"),
                         ("Referrer-Policy", "no-referrer"), ("X-Frame-Options", "DENY")]:
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(b)

        def _json(self, code, obj):
            self._send(code, json.dumps(obj, ensure_ascii=False))

        def _host_ok(self):
            return self.headers.get("Host", "") in cfg["hosts"]

        def do_GET(self):
            if not self._host_ok():
                return self._send(403, "Forbidden", "text/plain")
            path = urlparse(self.path).path
            if path in ("/", "/index.html"):
                st = validation_doc_state(project, live={"token": token})
                return self._send(200, render_str("validation_doc.html", f"{project} · {doc_type(project)['title']}", st), "text/html")
            if path == "/final" and final_path(project).exists():
                return self._send(200, render_str("final_doc.html", f"{project} · {doc_type(project)['final_label']}",
                                                  final_doc_state(project, live={"token": token})), "text/html")
            if path == "/api/final-state" and final_path(project).exists():
                return self._json(200, final_doc_state(project, live={"token": token}))
            if path == "/api/state":
                return self._json(200, validation_doc_state(project, live={"token": token}))
            if path in readonly and readonly[path].exists():
                return self._send(200, readonly[path].read_bytes(), "text/html")
            return self._send(404, "Not found", "text/plain")

        def do_POST(self):
            origin = self.headers.get("Origin")
            if not self._host_ok() or self.headers.get("X-PM-Token") != token or (origin and origin not in cfg["origins"]):
                return self._json(403, {"ok": False, "error": "Forbidden"})
            route = urlparse(self.path).path
            if route not in ("/api/save", "/api/save-final"):
                return self._json(404, {"ok": False, "error": "Not found"})
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                length = 0
            if length <= 0 or length > 8_000_000:
                return self._json(413, {"ok": False, "error": "Request too large or empty"})
            try:
                body = json.loads(self.rfile.read(length).decode("utf-8"))
                if not isinstance(body, dict):
                    raise ValueError("Invalid request")
                with lock:
                    res = commit_final_edit(project, body) if route == "/api/save-final" else commit_edit(project, body)
            except ScopeConflict as e:
                return self._json(409, {"ok": False, "error": str(e)})
            except (ValueError, KeyError, json.JSONDecodeError) as e:
                return self._json(400, {"ok": False, "error": str(e)})
            except SystemExit:
                return self._json(400, {"ok": False, "error": "Project check failed"})
            if route == "/api/save-final":
                print(f"SAVED final {stem} v{res.get('final_version')}", flush=True)
                return self._json(200, {"ok": True, "result": res, "state": final_doc_state(project, live={"token": token})})
            print(f"SAVED {stem} v{res['scope_version']} ({res['run']})", flush=True)
            return self._json(200, {"ok": True, "result": res, "state": validation_doc_state(project, live={"token": token})})

    try:
        srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    except OSError:
        srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    p = srv.server_address[1]
    cfg["hosts"] = {f"127.0.0.1:{p}", f"localhost:{p}"}
    cfg["origins"] = {f"http://{h}" for h in cfg["hosts"]}
    url = f"http://127.0.0.1:{p}/"
    print(f"{doc_type(project)['label']} editor for {project}: {url}\nEdits are saved into {project}/ only. Press Ctrl+C to stop.", flush=True)
    if open_browser:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


# ---------------------------------------------------------------- final document (PM voice), written by /pm-scope
FORBIDDEN_IN_FINAL = [
    (r"Needs PM input", "a 'Needs PM input' marker (open items belong in the Open items section)"),
    (r"Drafting notes", "a 'Drafting notes' section"),
    (r"Ignored by the PM", "an 'Ignored by the PM' record (ignored questions are left out)"),
    (r"\*(?:Strong|Moderate|Weak)\*", "an evidence-strength label such as *Weak*"),
    (r"\((?:Strong|Moderate|Weak)(?:\s*[-/]\s*(?:Strong|Moderate|Weak))?\)", "an evidence-strength label such as (Weak)"),
    (r"\*\*PM input:\*\*", "a 'PM input:' block from the validation document"),
]
FINAL_EXTRA_HEADINGS = {"open items", "references"}


def _strip_code(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def doc_headings(text):
    """(level, title) of every markdown heading, outside comments and code fences."""
    out, fence = [], False
    for line in _strip_code(text).splitlines():
        if line.strip().startswith("```"):
            fence = not fence
            continue
        m = None if fence else re.match(r"^(#{1,3})\s+(.+?)\s*$", line)
        if m:
            out.append((len(m.group(1)), m.group(2)))
    return out


def _numbers(text):
    t = _strip_code(text)
    t = re.sub(r"\]\([^)]*\)", "]", t)                   # link targets
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r"\[(?:S|M|W|V)\d+(?:[–-](?:S|M|W|V)?\d+)?\]|\[PM[^\]]*\]", " ", t)   # citation tags
    t = re.sub(r"(?m)^\s*(?:[-*+]\s+)?\d+[.)]\s", " ", t)  # list numbering
    out = set()
    for tok in re.findall(r"\d[\d,]*(?:\.\d+)?", t):
        out.add(tok.replace(",", "").rstrip("."))
    return out


def finalize_check(project):
    """Mechanical guard on the PM-voice document: it may rewrite, never add facts. Compares scopes/<P>_<stem>.md with
    validation/<P>_<stem>_validation.md. Errors block /pm-scope from recording; warnings are shown to the PM."""
    fp, vp = final_path(project), validation_path(project)
    errors, warnings = [], []
    if not vp.exists():
        return {"ok": False, "errors": ["No validation document yet. Run /pm-validate first."], "warnings": []}
    if not fp.exists():
        return {"ok": False, "errors": ["No final document yet."], "warnings": []}
    final, val = fp.read_text(encoding="utf-8"), vp.read_text(encoding="utf-8")
    # 1. headings: every validation heading, in order, plus only Open items / References
    vh = [t for lv, t in doc_headings(val)][1:]
    vh = [t for t in vh if not t.lower().startswith("drafting notes") and t.lower() not in FINAL_EXTRA_HEADINGS]
    fh = [t for lv, t in doc_headings(final)][1:]
    extra = [t for t in fh if t.lower() in FINAL_EXTRA_HEADINGS]
    core = [t for t in fh if t.lower() not in FINAL_EXTRA_HEADINGS]
    if core != vh:
        miss = [t for t in vh if t not in core]
        add = [t for t in core if t not in vh]
        if miss:
            errors.append("headings missing from the final document: " + "; ".join(miss[:8]))
        if add:
            errors.append("headings not in the template/validation document: " + "; ".join(add[:8]))
        if not miss and not add:
            errors.append("headings are in a different order than the template")
    if [t.lower() for t in extra].count("references") != 1:
        errors.append("the final document needs exactly one References section")
    # 2. forbidden validation artefacts
    for rx, what in FORBIDDEN_IN_FINAL:
        if re.search(rx, final):
            errors.append("contains " + what)
    # 3. citations: only tags the validated document cites, each with a reference entry
    tag_rx = r"\[((?:S|M|W|V)\d+)\]"
    vtags, ftags = set(re.findall(tag_rx, val)), set(re.findall(tag_rx, final))
    new = sorted(ftags - vtags)
    if new:
        errors.append("cites sources the validated document does not: " + ", ".join(new[:15]))
    refs = final.split("\n## References", 1)[1] if "\n## References" in final else ""
    entries = set(re.findall(r"(?m)^\s*[-*]\s*\[((?:S|M|W|V)\d+)\]", refs))
    body = final.split("\n## References", 1)[0]
    cited = set(re.findall(tag_rx, body))
    nolink = sorted(cited - entries)
    if nolink:
        errors.append("cited in the text but missing from References: " + ", ".join(nolink[:15]))
    unused = sorted(entries - cited)
    if unused:
        warnings.append("References entries never cited in the text: " + ", ".join(unused[:15]))
    # 4. numbers: nothing new
    newnum = sorted(_numbers(final) - _numbers(val), key=lambda x: (len(x), x))
    if newnum:
        errors.append("numbers that are not in the validated document: " + ", ".join(newnum[:20]))
    ftitle = (doc_headings(final) or [(1, "")])[0][1]
    flabel = doc_type(project)["final_label"]
    if not re.search(r"\b" + re.escape(flabel) + r"\s*$", ftitle, re.I):
        warnings.append(f"the title should end with '{flabel}' (the final document is not called '{doc_type(project)['label']}'): got '{ftitle}'")
    if not extra or "open items" not in [t.lower() for t in extra]:
        warnings.append("no Open items section (fine when the validated document has no open or weak items)")
    return {"ok": not errors, "errors": errors, "warnings": warnings}


def final_runs(project):
    return read_jsonl(ROOT / project / "log" / "final_runs.jsonl")


def final_status(project):
    """What /pm-scope needs to decide whether it may run, and what the page and brief show."""
    d = ROOT / project
    vp, fp = validation_path(project), final_path(project)
    vruns = validation_runs(project)
    last = vruns[-1] if vruns else None
    _, ctx = latest(project, "context")
    ctx_now = latest(project, "context")[0]
    vn, vsnap = latest(project, "val-ver")
    fn, fsnap = latest(project, "final-ver")
    fr = final_runs(project)
    lastf = fr[-1] if fr else None
    vtext = vp.read_text(encoding="utf-8") if vp.exists() else None
    ftext = fp.read_text(encoding="utf-8") if fp.exists() else None
    reasons = []
    if not vp.exists():
        reasons.append("No validation document. Run /pm-validate first.")
    elif last and last.get("context_version") != f"v{ctx_now}":
        reasons.append(f"The validation document was built from context {last.get('context_version')}, but the latest is v{ctx_now}. Run /pm-validate first.")
    elif vsnap and vsnap.read_text(encoding="utf-8") != vtext:
        reasons.append("The validation document was edited by hand after its last saved version. Run /pm-validate or save it in the editor first.")
    # Discrepancies the PM should see before /pm-scope. "hard" ones are also in `reasons` (can_run is false);
    # "soft" ones warn: the final can still be written, but it may miss newer input.
    disc = [{"kind": "validation", "severity": "hard", "detail": r} for r in reasons]
    try:
        integ = verify_versions(project, seal=False)
        if integ.get("issues"):
            msg = f"Version integrity: {len(integ['issues'])} issue(s) in sealed context, research or validation files. Run pm.py verify {project}."
            reasons.append(msg)
            disc.append({"kind": "integrity", "severity": "hard", "detail": msg})
    except Exception:
        pass
    pend = len(read_jsonl(d / "log" / "pm_input_pending.jsonl"))
    if pend:
        disc.append({"kind": "pending-input", "severity": "soft",
                     "detail": f"{pend} PM input item(s) saved but not yet in the context (answers, editor edits or final-page edits). /pm-validate folds them in; this final would not contain them."})
    try:
        unread = plan(project, "references").get("to_read", [])
    except Exception:
        unread = []
    if unread:
        disc.append({"kind": "unread-references", "severity": "soft",
                     "detail": f"{len(unread)} reference file(s) or URL(s) not yet read: {', '.join(map(str, unread[:5]))}. Run /pm-research first if they matter."})
    return {
        "validation": {"exists": vp.exists(), "version": vn or None, "context_version": last.get("context_version") if last else None,
                       "summary": last.get("summary") if last else None, "last_run_ts": last.get("ts") if last else None,
                       "last_run_source": last.get("source", "pm-validate") if last else None},
        "context_latest": f"v{ctx_now}" if ctx else None,
        "final": {"exists": fp.exists(), "version": fn or None,
                  "hand_edited": bool(fsnap) and ftext is not None and fsnap.read_text(encoding="utf-8") != ftext,
                  "validation_version_used": lastf.get("validation_version") if lastf else None,
                  "context_version_used": lastf.get("context_version") if lastf else None,
                  "stale": bool(lastf) and (lastf.get("validation_version") != (vn or None) or lastf.get("context_version") != (last.get("context_version") if last else None))},
        "can_run": not reasons, "reasons": reasons, "discrepancies": disc,
    }


def snapshot_final(project):
    fp = final_path(project)
    if not fp.exists():
        return None
    text = fp.read_text(encoding="utf-8")
    n, p = latest(project, "final-ver")
    if p and p.read_text(encoding="utf-8") == text:
        return n
    n, newp = next_path(project, "final-ver")
    newp.parent.mkdir(parents=True, exist_ok=True)
    newp.write_text(text, encoding="utf-8")
    return n


def finalize_record(project, run):
    chk = finalize_check(project)
    if not chk["ok"]:
        return {"recorded": False, **chk}
    st = final_status(project)
    d = ROOT / project
    rec = {"ts": now(), "run": run, "final_version": snapshot_final(project), "validation_version": st["validation"]["version"],
           "context_version": st["validation"]["context_version"], "final_sha": sha(final_path(project).read_text(encoding="utf-8")),
           "warnings": chk["warnings"]}
    integ = verify_versions(project, seal=False)
    rec["warnings"] += [i["detail"] for i in integ["issues"]]
    if not integ["issues"]:
        verify_versions(project, seal=True)
    append_jsonl(d / "log" / "final_runs.jsonl", rec)
    build_final_doc(project)
    build_brief(project)
    return {"recorded": True, **rec, "errors": []}


def record_final_edit(project, run=None, source="editor", base_hash=None):
    """The PM edited scopes/<P>_<stem>.md (in the final page or by hand). Save it as the next final version.
    The sources do not change: the edit keeps the validation and context versions the document was written from.
    No fact guard here: this is the PM's own text (final-check still runs on /pm-scope)."""
    fp = final_path(project)
    if not fp.exists():
        raise ValueError("No final document yet. Run /pm-scope first.")
    text = fp.read_text(encoding="utf-8")
    if base_hash is not None and sha(text) != base_hash:
        raise ScopeConflict("The final document changed since this page loaded. Reload and try again.")
    n, snap = latest(project, "final-ver")
    if snap and snap.read_text(encoding="utf-8") == text:
        return {"recorded": False, "final_version": n, "reason": "no change since the last saved version"}
    st = final_status(project)
    fr = final_runs(project)
    lastf = fr[-1] if fr else None
    rec = {"ts": now(), "run": run or f"R-{dt.datetime.now():%Y%m%d-%H%M%S}-final-edit", "source": source, "final_version": snapshot_final(project),
           "validation_version": (lastf or {}).get("validation_version", st["validation"]["version"]),
           "context_version": (lastf or {}).get("context_version", st["validation"]["context_version"]),
           "final_sha": sha(text), "warnings": []}
    integ = verify_versions(project, seal=False)
    if not integ["issues"]:
        verify_versions(project, seal=True)
    append_jsonl(ROOT / project / "log" / "final_runs.jsonl", rec)
    append_jsonl(events_path(project), {"ts": rec["ts"], "run": rec["run"], "skill": "pm-scope", "step": "final-edit", "type": "version",
                 "status": "ok", "actor": "pm", "summary": f"PM edited the final document: saved as final v{rec['final_version']}",
                 "details": [f"Source: {source}", f"Still based on validation v{rec['validation_version']}, context {rec['context_version']}"],
                 "files": [f"scopes/{fp.name}"]})
    try:   # the edit also becomes queued PM input, so the next /pm-validate keeps it; this refreshes every report
        imp = import_final_edits(project)
    except ValueError:
        imp = {"queued": [], "skipped": []}
    build_log(project)
    build_final_doc(project)
    build_brief(project)
    return {"recorded": True, **rec, "queued_pm_input": [q["id"] for q in imp["queued"]]}


def _final_sections(text):
    """Split a final document into {heading: body}. The header table (between the title and the first group heading) is keyed 'HDR'."""
    out, cur, buf, titled = {}, "HDR", [], False
    for line in text.splitlines():
        if line.startswith("# "):
            if not titled:
                titled = True            # document title
                continue
            out[cur] = "\n".join(buf).strip()
            cur, buf = None, []          # group heading (# Why, # Who, ...)
            continue
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            if cur is not None:
                out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
            continue
        buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf).strip()
    return out


def import_final_edits(project, from_version=None, dry_run=False):
    """Queue the sections the PM changed in the final document as section-edit items in log/pm_input_pending.jsonl.
    Compares the final document (or saved final version --from N) with the last GENERATED final version before it."""
    d = require(project)
    t = doc_type(project)
    fp = final_path(project)
    vers = dict(versions(project, "final-ver"))
    gen = sorted({r.get("final_version") for r in final_runs(project) if not r.get("source") and r.get("final_version")})
    if from_version is not None:
        if from_version not in vers:
            raise ValueError(f"No saved final version v{from_version}.")
        target, target_label = vers[from_version].read_text(encoding="utf-8"), f"v{from_version}"
        cands = [g for g in gen if g < from_version and g in vers]
    else:
        if not fp.exists():
            raise ValueError("No final document yet. Run /pm-scope first.")
        target, target_label = fp.read_text(encoding="utf-8"), "current file"
        cands = [g for g in gen if g in vers]
    if not cands:
        raise ValueError("No generated final version to compare against.")
    base_n = cands[-1]
    base = vers[base_n].read_text(encoding="utf-8")
    bsec, tsec = _final_sections(base), _final_sections(target)
    by_name = {}
    for sec in questions(project_type(project)):
        by_name[sec["name"].strip().lower()] = sec
    run = f"R-{dt.datetime.now():%Y%m%d-%H%M%S}-final-import"
    vn = latest(project, "val-ver")[0]
    pend_path = d / "log" / "pm_input_pending.jsonl"
    seen = {(r.get("id"), r.get("answer")) for f in ("pm_input_pending.jsonl", "pm_input_applied.jsonl") for r in read_jsonl(d / "log" / f)}
    queued, skipped = [], []
    for key, new in tsec.items():
        old = bsec.get(key)
        if old is not None and old.strip() == new.strip():
            continue
        if key in ("Open items", "References"):
            skipped.append({"section": key, "reason": "not a template section"})
            continue
        sec = questions_header(t) if key == "HDR" else by_name.get(key.strip().lower())
        if not sec:
            skipped.append({"section": key, "reason": "not a template section"})
            continue
        if not new.strip():
            skipped.append({"section": key, "reason": "now empty; nothing to queue"})
            continue
        if (sec["id"], new) in seen:
            skipped.append({"section": key, "reason": "already queued or applied"})
            continue
        queued.append({"ts": now(), "run": run, "kind": "section-edit", "id": sec["id"],
                       "section": f"{sec['id']} · {sec['group']} › {sec['name']}",
                       "question": "PM rewrote this section of the final document. Treat the text as PM input; keep its citations.",
                       "answer": new, "answers_questions": [], "scope_version": vn, "source": "final-import"})
    if queued and not dry_run:
        ids = {q["id"] for q in queued}
        keep = [r for r in read_jsonl(pend_path) if not (r.get("source") == "final-import" and r.get("id") in ids)]   # a newer edit replaces an older queued one
        if pend_path.exists():
            pend_path.unlink()
        for it in keep + queued:
            append_jsonl(pend_path, it)
        append_jsonl(events_path(project), {"ts": now(), "run": run, "skill": "pm-scope", "step": "final-import", "type": "decision",
                     "status": "ok", "actor": "PM", "summary": f"Queued {len(queued)} edited final section(s) as PM input",
                     "details": [f"{q['id']}" for q in queued] + [f"Compared {target_label} with generated final v{base_n}"],
                     "files": [f"scopes/{fp.name}"]})
        build_log(project)
        if validation_path(project).exists():
            build_validation_status(project); build_evaluate(project); build_validation_doc(project)
        build_final_doc(project); build_brief(project)
    return {"queued": [{"id": q["id"], "section": q["section"], "chars": len(q["answer"])} for q in queued],
            "skipped": skipped, "compared": f"{target_label} vs generated final v{base_n}", "dry_run": dry_run,
            "next": "Run /pm-validate to fold these into the next context version, then /pm-scope." if queued else None}


def questions_header(t):
    return {"id": "HDR-1", "group": "Header", "name": "Document header"}


def commit_final_edit(project, body):
    """Server mode: write the PM's edited final markdown, then record it as the next version."""
    fp = final_path(project)
    text = body.get("final_md")
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Empty document")
    if len(text.encode("utf-8")) > MAX_SCOPE_BYTES:
        raise ValueError("Document too large")
    if fp.exists() and sha(fp.read_text(encoding="utf-8")) != body.get("base_hash"):
        raise ScopeConflict("The final document changed since this page loaded. Reload and try again.")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not text.endswith("\n"):
        text += "\n"
    fp.write_text(text, encoding="utf-8")
    return record_final_edit(project, source="editor")


def final_doc_state(project, live=None):
    fp = final_path(project)
    if not fp.exists():
        die(f"No scopes/{project}_{doc_type(project)['stem']}.md yet. Run /pm-scope {project} first.")
    text = fp.read_text(encoding="utf-8")
    if not versions(project, "final-ver"):
        snapshot_final(project)
    st = final_status(project)
    return {"project": project, "doc": doc_cfg(project), "generated": now(), "md": text, "hash": sha(text), "status": st, "live": live,
            "links": {"validation": f"reports/{project}_{doc_type(project)['stem']}_validation.html",
                      "status": f"reports/{project}_{doc_type(project)['stem']}_validation_status.html",
                      "evaluation": f"reports/{project}_evaluation.html", "brief": f"reports/{project}_brief.html"}}


def build_final_doc(project):
    data = final_doc_state(project)
    return render("final_doc.html", f"{project} · {doc_type(project)['final_label']}", data,
                  ROOT / project / "reports" / f"{project}_{doc_type(project)['stem']}.html")



# ---------------------------------------------------------------- one-time migration: scope document -> validation document
def migrate_project(project):
    """Move a project from the old layout (the evidence-annotated document in scopes/, logs named scope_*) to the
    validation layout (validation/, validation_runs.jsonl, validation_versions/). Idempotent; contents are untouched,
    only names and paths change. scopes/ is left empty for the final PM-voice document written by /pm-scope."""
    d = require(project)
    t = project_type(project)
    stem = DOC_TYPES[t]["stem"]
    done = []
    (d / "validation").mkdir(exist_ok=True)
    (d / "scopes").mkdir(exist_ok=True)
    old_doc, new_doc = d / "scopes" / f"{project}_{stem}.md", d / "validation" / f"{project}_{stem}_validation.md"
    if old_doc.exists() and not new_doc.exists():
        old_doc.rename(new_doc)
        done.append(f"scopes/{old_doc.name} -> validation/{new_doc.name}")
    log = d / "log"
    old_v, new_v = log / "scope_versions", log / "validation_versions"
    renames = {}
    if old_v.is_dir():
        new_v.mkdir(exist_ok=True)
        rx = re.compile(re.escape(f"{project}_{stem}") + r"_v(\d+)\.md$")
        for f in sorted(old_v.iterdir()):
            m = rx.match(f.name)
            if m and not (new_v / f"{project}_{stem}_validation_v{m.group(1)}.md").exists():
                target = new_v / f"{project}_{stem}_validation_v{m.group(1)}.md"
                f.rename(target)
                renames[f"log/scope_versions/{f.name}"] = f"log/validation_versions/{target.name}"
        if not any(old_v.iterdir()):
            old_v.rmdir()
        done.append(f"{len(renames)} scope version file(s) renamed into log/validation_versions/")
    old_r, new_r = log / "scope_runs.jsonl", log / "validation_runs.jsonl"
    if old_r.exists() and not new_r.exists():
        out = []
        for r in read_jsonl(old_r):
            if r.get("scope_file"):
                r["scope_file"] = f"validation/{project}_{stem}_validation.md"
            out.append(json.dumps(r, ensure_ascii=False))
        new_r.write_text("\n".join(out) + "\n", encoding="utf-8")
        old_r.unlink()
        done.append("log/scope_runs.jsonl -> log/validation_runs.jsonl")
    seal = seal_path(project)
    if seal.exists() and renames:
        out = []
        for r in read_jsonl(seal):
            r["file"] = renames.get(r["file"], r["file"])
            if r.get("kind") == "scope-ver":
                r["kind"] = "val-ver"
            out.append(json.dumps(r, ensure_ascii=False))
        seal.write_text("\n".join(out) + "\n", encoding="utf-8")
        done.append("seal records rewritten for the renamed version files")
    rep = d / "reports"
    for old, new in ((f"{project}_{stem}_status.html", f"{project}_{stem}_validation_status.html"),
                     (f"{project}_{stem}.html", f"{project}_{stem}_validation.html")):
        if (rep / old).exists() and not (rep / new).exists():
            (rep / old).rename(rep / new)
            done.append(f"reports/{old} -> reports/{new}")
    for hidden in (".scope_questions.json", ".scope_status_pending.json"):
        if (log / hidden).exists():
            (log / hidden).rename(log / hidden.replace(".scope_", ".validation_"))
    # context versions: project root -> context/ ; brief: project root -> reports/
    crx = re.compile(re.escape(f"{project}_context") + r"_v(\d+)\.md$")
    moved = {}
    for f in sorted(d.iterdir()):
        if f.is_file() and crx.match(f.name) and not (d / "context" / f.name).exists():
            (d / "context").mkdir(exist_ok=True)
            f.rename(d / "context" / f.name)
            moved[f.name] = f"context/{f.name}"
    if moved:
        done.append(f"{len(moved)} context version file(s) moved into context/")
        if seal.exists():
            out = []
            for r in read_jsonl(seal):
                r["file"] = moved.get(r["file"], r["file"])
                out.append(json.dumps(r, ensure_ascii=False))
            seal.write_text("\n".join(out) + "\n", encoding="utf-8")
            done.append("seal records rewritten for the moved context files")
    old_b = d / f"{project}_brief.html"
    if old_b.exists():
        rep.mkdir(exist_ok=True)
        if not (rep / old_b.name).exists():
            old_b.rename(rep / old_b.name)
            done.append(f"{old_b.name} -> reports/{old_b.name}")
        else:
            old_b.unlink()
            done.append(f"stale root {old_b.name} removed (reports/ copy exists)")
    return done



BUILDERS = {"log": build_log, "brief": build_brief, "validation-status": build_validation_status,
            "evaluate": build_evaluate, "value": build_value, "validation-doc": build_validation_doc, "final-doc": build_final_doc}


def build(project, what):
    if what == "all":
        out = [build_log(project)]
        if (ROOT / project / "log" / "validation_runs.jsonl").exists():
            out += [build_validation_status(project), build_evaluate(project)]
        if validation_path(project).exists():
            out.append(build_validation_doc(project))
        if final_path(project).exists():
            out.append(build_final_doc(project))
        out.append(build_brief(project))
        return out
    return [BUILDERS[what](project)]


# ---------------------------------------------------------------- CLI
NOTE_AGENTS = ["research-reader", "market-researcher", "internet-researcher", "context-curator",
               "validation-writer", "scope-author", "value-summarizer"]
NOTES_CAP = 30


def notes_path(project, agent):
    return ROOT / project / "log" / f"agent_notes_{agent}.md"


def notes_cmd(project, agent, add, show_path):
    require(project)
    if agent not in NOTE_AGENTS:
        die(f"Unknown agent '{agent}'. Use one of: {', '.join(NOTE_AGENTS)}.")
    p = notes_path(project, agent)
    if show_path:
        print(p.relative_to(ROOT))
        return
    lines = [l for l in p.read_text(encoding="utf-8").splitlines() if l.startswith("- ")] if p.exists() else []
    if add:
        today = dt.date.today().isoformat()
        for t in add:
            t = " ".join(t.split())
            if t:
                lines.append(f"- {today}: {t}")
        lines = lines[-NOTES_CAP:]
        (ROOT / project / "log").mkdir(exist_ok=True)
        p.write_text(f"# Agent notes: {agent} ({project})\n_Project-only memory. Max {NOTES_CAP} lines; oldest dropped._\n\n"
                     + "\n".join(lines) + "\n", encoding="utf-8")
    if lines:
        print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser(description="PM workspace toolkit")
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("check"); a.add_argument("project"); a.add_argument("--init", action="store_true")
    a.add_argument("--run", default=None); a.add_argument("--skill", default="guard")
    a = sp.add_parser("verify"); a.add_argument("project"); a.add_argument("--seal", action="store_true")
    a.add_argument("--accept", action="store_true", help="accept edited files as the new sealed content (deleted files and gaps stay reported)")
    a = sp.add_parser("latest"); a.add_argument("project"); a.add_argument("kind")
    a = sp.add_parser("next"); a.add_argument("project"); a.add_argument("kind")
    a = sp.add_parser("plan"); a.add_argument("project"); a.add_argument("which", choices=list(LOCKS))
    a.add_argument("--force", action="store_true"); a.add_argument("--force-files", default="")
    a = sp.add_parser("lock-add"); a.add_argument("project"); a.add_argument("which", choices=list(LOCKS))
    a.add_argument("--file", required=True); a.add_argument("--tag", default="-"); a.add_argument("--status", default="Read")
    a = sp.add_parser("lock-web"); a.add_argument("project"); a.add_argument("--mode", required=True, choices=["market", "internet"])
    a.add_argument("--output", required=True); a.add_argument("--focus", default=""); a.add_argument("--sources", default="0")
    a = sp.add_parser("questions"); a.add_argument("project", nargs="?", default=None); a.add_argument("--json", action="store_true")
    a.add_argument("--type", choices=list(DOC_TYPES), default=None, help="template type (default: the project's type, else scope)")
    a = sp.add_parser("set-type"); a.add_argument("project"); a.add_argument("type", choices=list(DOC_TYPES))
    a.add_argument("--force", action="store_true")
    a = sp.add_parser("type"); a.add_argument("project")
    a = sp.add_parser("validate-record"); a.add_argument("project"); a.add_argument("--run", required=True)
    a = sp.add_parser("final-status"); a.add_argument("project")
    a = sp.add_parser("final-snapshot"); a.add_argument("project")
    a = sp.add_parser("final-check"); a.add_argument("project")
    a = sp.add_parser("final-edit-record"); a.add_argument("project")
    a = sp.add_parser("final-import"); a.add_argument("project"); a.add_argument("--from", dest="from_version", type=int, default=None)
    a.add_argument("--dry-run", action="store_true")
    a = sp.add_parser("final-record"); a.add_argument("project"); a.add_argument("--run", required=True)
    a = sp.add_parser("migrate"); a.add_argument("project")
    a = sp.add_parser("pm-queue"); a.add_argument("project"); a.add_argument("--json", action="store_true")
    a.add_argument("--applied", metavar="CONTEXT_VERSION", default=None, help="mark all pending answers as folded into this context version")
    a = sp.add_parser("serve"); a.add_argument("project"); a.add_argument("--port", type=int, default=8765)
    a.add_argument("--no-open", action="store_true")
    a = sp.add_parser("new-run"); a.add_argument("tag", nargs="?", default="run")
    a = sp.add_parser("log"); a.add_argument("project"); a.add_argument("--run", required=True)
    a.add_argument("--skill", required=True); a.add_argument("--step", default="")
    a.add_argument("--type", required=True, choices=TYPES); a.add_argument("--status", required=True, choices=STATUSES)
    a.add_argument("--actor", default="main"); a.add_argument("--summary", required=True)
    a.add_argument("--detail", action="append", default=[]); a.add_argument("--file", action="append", default=[])
    a.add_argument("--ts", default=None); a.add_argument("--no-build", action="store_true")
    a = sp.add_parser("notes"); a.add_argument("project"); a.add_argument("agent")
    a.add_argument("--add", action="append", default=[]); a.add_argument("--path", action="store_true")
    a = sp.add_parser("build"); a.add_argument("project"); a.add_argument("what", choices=list(BUILDERS) + ["all"])
    sp.add_parser("hook-refresh")
    a = ap.parse_args()

    if a.cmd == "check":
        r = check_project(a.project, a.init)
        if a.run and (ROOT / a.project / "log").is_dir():
            append_jsonl(events_path(a.project), {"ts": now(), "run": a.run, "skill": a.skill, "step": "guard", "type": "guard",
                         "status": "ok" if r["ok"] else "fail", "actor": "main", "details": r["errors"], "files": [],
                         "summary": "Project check passed" if r["ok"] else "Project check FAILED: " + "; ".join(r["errors"])})
        print(json.dumps(r, indent=2))
        sys.exit(0 if r["ok"] else 1)
    if a.cmd == "notes":
        notes_cmd(a.project, a.agent, a.add, a.path)
        return
    if a.cmd == "verify":
        require(a.project)
        r = verify_versions(a.project, a.seal, a.accept)
        print(json.dumps(r, indent=2))
        sys.exit(0 if r["ok"] else 1)
    if a.cmd == "latest":
        require(a.project) if a.kind != "context" else None
        n, p = latest(a.project, a.kind)
        print(p.relative_to(ROOT) if p else "")
    elif a.cmd == "next":
        n, p = next_path(a.project, a.kind)
        print(p.relative_to(ROOT))
    elif a.cmd == "plan":
        require(a.project)
        ff = [x.strip() for x in a.force_files.split(",") if x.strip()]
        print(json.dumps(plan(a.project, a.which, a.force, ff), indent=2))
    elif a.cmd == "lock-add":
        require(a.project)
        print(lock_add(a.project, a.which, a.file, a.tag, a.status))
    elif a.cmd == "lock-web":
        require(a.project)
        lock_web(a.project, a.mode, a.output, a.focus, a.sources)
        print("LOCK: web run recorded")
    elif a.cmd == "questions":
        if a.project:
            require(a.project)
        q = questions(a.type or (project_type(a.project) if a.project else DEFAULT_TYPE))
        if a.json:
            print(json.dumps(q, indent=2))
        else:
            for s in q:
                print(f"{s['id']:8} [{s['stage']}] {s['group']} > {s['name']}")
                for x in s["questions"]:
                    print(f"   {x['id']:10} {x['text']}")
            print(f"\n{len(q)} sections, {sum(len(s['questions']) for s in q)} questions")
    elif a.cmd == "set-type":
        check = check_project(a.project, init=True)
        if not check["ok"]:
            die("PROJECT CHECK FAILED: " + "; ".join(check["errors"]))
        print(json.dumps(set_project_type(a.project, a.type, a.force)))
    elif a.cmd == "type":
        r = check_project(a.project, init=True)
        if not r["ok"]:
            die("PROJECT CHECK FAILED: " + "; ".join(r["errors"]))
        c = DOC_TYPES[r["type"]]
        print(json.dumps({"type": r["type"], "declared": r["type_declared"], "label": c["label"], "stem": c["stem"],
                          "template": f"templates/{c['template']}", "context_template": c["context_template"],
                          "guide": c["guide"], "validation_document": f"validation/{a.project}_{c['stem']}_validation.md", "final_document": f"scopes/{a.project}_{c['stem']}.md",
                          "stage_default": c["stage_default"]}, indent=2))
    elif a.cmd == "validate-record":
        rec = validate_record(a.project, a.run)
        build_validation_status(a.project); build_evaluate(a.project); build_validation_doc(a.project); build_brief(a.project)
        print(json.dumps({"recorded": True, "summary": rec["summary"], "warnings": rec["warnings"]}, indent=2))
    elif a.cmd == "final-status":
        require(a.project)
        print(json.dumps(final_status(a.project), indent=2))
    elif a.cmd == "final-snapshot":
        require(a.project)
        n = snapshot_final(a.project)
        print(json.dumps({"final_version": n}))
    elif a.cmd == "final-check":
        require(a.project)
        r = finalize_check(a.project)
        print(json.dumps(r, indent=2, ensure_ascii=False))
        sys.exit(0 if r["ok"] else 1)
    elif a.cmd == "final-edit-record":
        require(a.project)
        try:
            r = record_final_edit(a.project, source="hand edit")
        except ValueError as e:
            die(str(e))
        print(json.dumps(r, indent=2, ensure_ascii=False))
    elif a.cmd == "final-import":
        require(a.project)
        try:
            r = import_final_edits(a.project, a.from_version, a.dry_run)
        except ValueError as e:
            die(str(e))
        print(json.dumps(r, indent=2, ensure_ascii=False))
    elif a.cmd == "final-record":
        require(a.project)
        r = finalize_record(a.project, a.run)
        print(json.dumps(r, indent=2, ensure_ascii=False))
        sys.exit(0 if r["recorded"] else 1)
    elif a.cmd == "migrate":
        moved = migrate_project(a.project)
        append_jsonl(events_path(a.project), {"ts": now(), "run": "migrate", "skill": "pm-validate", "step": "migrate", "type": "write",
                     "status": "ok", "actor": "main", "summary": "Migrated to the validation layout" if moved else "Already on the validation layout",
                     "details": moved, "files": []})
        build(a.project, "all")
        print(json.dumps({"migrated": moved}, indent=2))
    elif a.cmd == "pm-queue":
        items = pm_queue(a.project, a.applied)
        if a.json or a.applied:
            print(json.dumps({"pending": 0 if a.applied else len(items), "applied": len(items) if a.applied else 0,
                              "items": items}, indent=2, ensure_ascii=False))
        else:
            print(f"{len(items)} PM answers pending for the next context version")
            for it in items:
                print(f"  {it['id']:10} {' '.join(it['answer'].split())[:100]}")
    elif a.cmd == "serve":
        serve(a.project, a.port, not a.no_open)
    elif a.cmd == "new-run":
        print(f"R-{dt.datetime.now():%Y%m%d-%H%M%S}-{a.tag}")
    elif a.cmd == "log":
        d = require(a.project)
        ev = {"ts": a.ts or now(), "run": a.run, "skill": a.skill, "step": a.step or a.skill,
              "type": a.type, "status": a.status, "actor": a.actor, "summary": a.summary,
              "details": a.detail, "files": a.file}
        append_jsonl(events_path(a.project), ev)
        if not a.no_build:
            build_log(a.project); build_brief(a.project)
        print(f"LOGGED [{a.type}/{a.status}] {a.summary}")
    elif a.cmd == "build":
        require(a.project)
        for p in build(a.project, a.what):
            print(f"BUILT {p.relative_to(ROOT)}")
    elif a.cmd == "hook-refresh":
        try:
            payload = json.load(sys.stdin)
            fp = Path((payload.get("tool_input") or {}).get("file_path", "")).resolve()
            parts = fp.relative_to(ROOT).parts
            if parts and check_project(parts[0])["ok"] and not fp.name.endswith(".html"):
                if len(parts) == 3 and parts[1] == "validation" and fp.name == f"{parts[0]}_{doc_type(parts[0])['stem']}_validation.md":
                    build_validation_doc(parts[0])
                elif len(parts) == 3 and parts[1] == "scopes" and fp.name == f"{parts[0]}_{doc_type(parts[0])['stem']}.md":
                    build_final_doc(parts[0])
                build_brief(parts[0])
        except Exception:
            pass
        sys.exit(0)


if __name__ == "__main__":
    main()
