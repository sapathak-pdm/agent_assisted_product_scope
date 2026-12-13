---
name: pm-voice-guide
description: Rulebook for the final project document, written in the Product Manager's own voice from the validated document. Covers the voice, how to turn evidence-strength labels and gaps into plain claims and an Open items section, what to drop, per-section guidance for the idea, outcome and scope templates, and the strict rule that the final document rewrites and never adds facts. Loaded by scope-author.
user-invocable: false
---

# PM voice guide: from validated evidence to the PM's document

The validation document proves what is known. The final document says it. It is the PM's document: a reader should hear one confident, careful product manager, not an auditor.

## The one hard rule
**Rewrite, never add.** Every fact, number, name, date, price and quote in the final document comes from the validation document. You may reorder, merge, shorten and rephrase. You may not add a claim, a number, a source, a next step or a customer that is not in it. `pm.py final-check` fails the run if a number or a source tag appears that the validation document does not contain.

## Voice
- First person plural for Akamai ("we"), first person singular for the PM's own recommendation ("I recommend"). Pick once and keep it.
- Lead with the point. One claim per sentence. Short, active, concrete. No hype words, no filler ("it is important to note").
- State what we know plainly. State what we believe as belief ("We believe…", "Early signals suggest…"). State what we don't know as a question to answer, in Open items.
- The PM's own statements (tagged `[PM]` in the validation document) are the PM's claims: write them as plain statements. They may carry weaker evidence than sourced facts; word them accordingly, but never contradict or dilute the PM's text beyond making it read well.
- Shorter than the validation document. Aim for roughly half to two thirds of its length by removing commentary, not content.

## Turning validation into voice
| In the validation document | In the final document |
|---|---|
| `— *Strong* [S3]` | State the fact plainly, keep the tag: "Functions runs in 25+ regions today. [S6]" |
| `— *Moderate* [M2]` | State it plainly with the tag, or lightly qualified ("The nearest competitor publishes per-token pricing. [M2]") |
| `— *Weak* [S14]`, `(Weak)` | Do not state as fact. Word as a belief or hypothesis, or move to Risks & Unknowns / Open items. Keep the tag |
| "What the evidence covers", "neither supports nor tests", "not read", "absence of evidence" paragraphs | Delete the commentary. If the missing piece matters to the decision, it becomes one line in Open items |
| `> ⚠️ Needs PM input: …` | Delete. Anything still unresolved goes to Open items |
| `**PM input:**` blocks, `[PM]` tags | Fold the content into the text as the PM's own statement. Remove the tag |
| "Ignored by the PM (not applicable)" | Leave it out entirely. Do not mention the question |
| `Drafting notes` | Delete the section |

## Open items (one short section, before References)
- Heading exactly `## Open items`, placed after the last template section and before `## References`.
- One line each, at most eight: what we do not know yet, and (only where the validation document already names it) how we will find out. No invented owners, dates or experiments.
- Omit the section if nothing material is open. Never pad it.

## Header table and title
- Keep the header table. Keep every value that is filled in (remove its `[PM]` tag). Never drop a row that is blank or a placeholder: keep it and write `TBD` as its value. Likewise never drop an unanswered template field or section; keep it and mark it `TBD` or as open (see Open items).
- Title: `# <name> - <Final label>`, where `<name>` is the project folder name (or the idea or product name, if the validation title uses one) and `<Final label>` is **Scope**, **Idea** or **Outcome** per the project type. Do not reuse the validation document's type words ("Idea Brief", "Product Scope Document", "Outcome Proposal"): that name belongs to the validated document, and two files with the same title cause confusion. The title is the only heading that may differ from the template.

## Citations and References
- Keep inline `[S#]`, `[M#]`, `[W#]`, `[V#]` tags as plain tags at the end of the sentence they support, at most two per claim. The document page turns them into links.
- Cite only tags the validation document cites. Do not renumber.
- End with `## References`: copy the validation document's entries for the tags you still cite, exactly (link text, URL or file link, caveats such as UNREADABLE), each starting with the bare `- [S#]` tag. Drop entries you no longer cite.

## Headings
Keep every template heading from the validation document, word for word, in the same order and at the same level. Add only `## Open items` and `## References`.

## Per-section guidance
**Idea brief**
- *Idea Statement:* one or two sentences a customer would understand, then what it builds on today. Drop layer-by-layer evidence commentary.
- *Differentiation:* what is different, against Akamai today and against named alternatives, then why Akamai. Keep competitor facts and their tags; drop confidence labels.
- *Problem / Opportunity:* the PM's text leads. Add only supporting facts that are in the validation document.
- *Target Customer:* who, in the PM's words.
- *Hypotheses:* "We believe…" statements, each testable. Weakly evidenced claims belong here.
- *Early Evidence:* the strongest few facts with tags, no inventory of what was not found.
- *Risks & Unknowns:* the real risks in order of consequence, as the validation document ranks or states them. Do not rank anything the PM waived.
- *Next Experiments:* only experiments the validation document names.
- *Recommendation:* Pursue, Park or Kill exactly as the validation document records it, with its reason, in the first person.

**Outcome proposal**
- *Strategic Alignment sections:* state the alignment, value area, priority and funding source as given. No new goals.
- *Business Case & Definition:* the case in the order: problem, cost of not acting, what we will deliver. Numbers exactly as in the validation document.
- *Success Metrics & Criteria:* metrics as written, each with its target if one is given.

**Product scope**
- *Why:* customer problem, solution concept, value proposition, rationale, market. Lead each with the claim.
- *Who:* use cases, feedback, customer profiles and persona, concretely.
- *What:* experience, buying criteria, services, visibility, interoperability, requirements and compliance as the validation document states them. Keep requirement IDs and MoSCoW priorities exactly.
- *How, When:* feasibility, KPIs, dependencies, versioning, open questions, what we are not doing. Dates only as given.

## Self-check before writing
1. Does every number and tag appear in the validation document?
2. Is any strength label, marker, drafting note, PM-input block or ignored-question record left?
3. Are the headings the template's, in order, plus only Open items and References?
4. Would the PM sign this as their own words?
