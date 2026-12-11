# Parts 3, 4, 6, 7 — bullets

11 Dec 2026. These four parts were unowned; a Monday publish cannot wait for an owner. Bullets only, one claim and
one anchor per line, same rules as Parts 1–2. Written against the ceiling in `SHIP.md` (1,400 words total, so these
four get roughly 700 between them).

## Part 3 — reading stays human, the arrangement is what moves

- **The turn is not "let the AI read it".** The reader still decides whether to trust the paper and whether to use it; what moves is the arrangement — which paragraph does what, and how the review blocks land. — `demo/claims-check.md`, table (b): six spoken claims against the text, two hold, four hold partly, none fails outright.
- **A recording of a reading is unusable to a second person.** A voice memo of someone thinking aloud gives no position: you cannot tell whether paragraph 7 is where you are, and you cannot check a sentence you cannot find. — the same passage read aloud in arm B is 17 edges long and has no node a listener can point at until it is drawn.
- **The map lands in seconds because it is spatial.** Once ¶1–¶3 sits above ¶4–¶11, a reader can see that the review does not continue the introduction's narrowing; it re-derives what ¶3 announced. — `demo/combined.mmd`; the relation the map makes visible is `two-pass`, not a longer ladder.
- **What the delegation actually buys: a second reader can check it without hearing you.** Every node carries a short quote and a page, so checking is a lookup, not a re-reading. — `demo/claims-check.md`, table (a): 9 of 11 paragraphs verified, 2 inferred, 0 unverified.
- **Concession, stated once:** the arrangement is the cheap half. The judgement of whether the argument is any good is untouched by any of this, and no map replaces it. — Part 6 returns to this; do not resolve it here.
- **Trap:** this part slides into a claim about AI capability. It is a claim about artefact shape — a diagram can be handed over, a narration cannot.

## Part 4 — what a skill is, in plain words

- **A skill is a written routine, not a smarter model.** Same model, same paper; what changes is that the steps, the output shape and the checks are written down before the reading starts. — `skill/SKILL.md`, "Input and output contract (stated before any reading)".
- **It has to be written down before the work, or it is not a routine.** The contract is stated out loud, in order, and cannot be revised mid-read. — `skill/SKILL.md`, same section, first line of the instruction to the mapper.
- **It has to produce an object, or it is advice.** The skill ends in five named outputs: section boundaries with pages, a paragraph inventory, one map per section, a claims table, a limits list. — `skill/SKILL.md`, "Outputs" 1–5.
- **It has to fail out loud.** The skill carries a refusal list and an applicability section: humanities essays, book reviews, purely theoretical pieces, non-English texts, papers with no discrete review, and any request to judge whether the paper is good. — `skill/SKILL.md`, applicability limits.
- **It has to be revisable by evidence, and the revisions have to be visible.** v1.1 added four rules because two runs on other papers broke it; each is logged as a named failure with what happened. — `skill/SKILL.md`, "What the runs actually broke", F-1 to F-7; v1.2 adds F-8 on 8 Dec (commit `0699124`).
- **Why this matters for a reader:** a skill is the difference between "I read it carefully" and "here is the route I took, run it and see if you land in the same place".

## Part 6 — a map orients you; it does not read for you

- **The map answers one question and refuses the rest.** Which paragraph does what, and where the review lands. It does not say whether the study is sound, whether the sample is big enough, or whether the finding travels. — `skill/SKILL.md`, applicability limits; `demo/README.md`, "What these maps do NOT show".
- **Everything the map claims is checkable in one move.** A node names a quote; the quote is on a page; the reader looks. If the quote is not there, the node is wrong and the map is wrong. — `demo/claims-check.md`, table (a) column "anchor".
- **Dashed edges are the honest part.** An implicit landing is drawn dashed and marked inferred, not upgraded to a solid line because the reading felt right. — `demo/review-map.mmd`; `comparison/results.md` §3, arm C keeps its implicit landings dashed.
- **The failure mode to expect is a tidier argument than the paper made.** Edges labelled `documents` or `feeds` can rest on topic adjacency, which makes the paper look more coherent than it is; v1.1 added an edge gate for exactly this. — `skill/SKILL.md`, F-7.
- **Second failure mode: the wrong grain.** One node per paragraph, per study, or per construct are all defensible, and the map means something different in each. The skill fixes a default and requires merges to be logged. — `skill/SKILL.md`, F-5.
- **Series rule, collected here from Part 2:** the agent reasons and arranges, the paper supplies the facts, the person judges. This is the one line the entry is allowed to repeat.

## Part 7 — the reader's own paper

- **The route is four relations, not a template.** Unstated landing · gap arriving through evidence · ladder as succession · anchors. Name them before opening the paper; a map that has them is checkable, one that does not is decoration. — `comparison/preregistration.md`, the four registered relations (commit `0a7a349`).
- **Start with the introduction only.** Three paragraphs are enough to see whether the paper narrows, and enough to stop if it does not. — `skill/SKILL.md`, default scope: Introduction and literature review, up to Method.
- **Mark your own narration, then check it.** Say what each paragraph does out loud, write it down, then find the sentence that licenses each claim. The four claims that half-held in the demo were found this way, not by reading more carefully. — `demo/claims-check.md`, table (b).
- **Publish the limits with the map.** A map without its limits list reads as a verdict on the paper. — `demo/README.md`, "What these maps do NOT show".
- **One sentence on what comes next:** a later stage takes the reader's own PDF in the browser. That is next stage, not this entry. — `outline-en.md`, closing note.
- **Close on the instruction, not on a summary.** End with the four relations and the first paragraph to open. Do not add a conclusion paragraph.