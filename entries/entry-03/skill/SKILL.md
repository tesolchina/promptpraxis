---
name: intro-mapper
description: Map the rhetorical structure of a conventional empirical paper's Introduction and literature review (up to Method) into a checkable paragraph-by-paragraph inventory and section map. Use when the user hands you a paper (PDF or text) and wants to see how its argument is built — which paragraph does what move, how review blocks land on the present study, and where the research question sits — with every node and edge anchored to a page and a short quote. Do not use for humanities essays, book reviews, purely theoretical pieces, annotated bibliographies, non-English texts, papers with no discrete review section, or any request to judge whether the paper is good; this skill maps structure only.
---

# intro-mapper

**Version.** v1.2, 8 December 2026. v1 was written from the demonstration; v1.1 adds the four rules the second and third
runs showed were missing (layout check, grain default, milestone alternatives, edge gate). v1.2 scopes the ladder rule —
which v1.1 stated without a span, and which read as a blanket ban — after two operators ran the routine without narration
and both reported the paper as two-pass. The worked example behind the skill is [`../demo/`](../demo/); the two runs
behind v1.1 are [`runs/`](runs/); the two external packages behind v1.2 are
[`../comparison/arm-d-andy/`](../comparison/arm-d-andy/) and `arm-e-winnie` (private, pending deposit).

## What this solves in one sentence

A reader stuck on a paper cannot tell which paragraph does what; this skill turns a read-through into a structure map that a second reader can check paragraph by paragraph against the page.

## Input and output contract (stated before any reading)

State this contract out loud, in order, before opening the paper. Do not revise it mid-read.

**Inputs**

- One paper, PDF or text.
- The section(s) to map. Default: Introduction and literature review, up to the start of Method.

**Outputs**

1. Section boundaries with page numbers, and the paragraph count for each mapped section.
2. A paragraph inventory: one line per paragraph — move label + a 3–8 word anchor quote.
3. One map per section (Mermaid). One relation map between sections only if explicitly asked.
4. A claims table: every node and edge → page → anchor quote → `verified` / `inferred` / `unverified`.
5. A divergence table, only when a human narration is the input: what the reader said vs what the page says.
6. A plain-sentence list of what the map cannot show.
7. The reader's first rep: numbered actions for their own paper.

**Who judges and how**

- Every element must be checkable against the paper: a page number and a quoted phrase behind it.
- The map is a claim about structure, not a summary and not an evaluation.
- If the input is paywalled, the map is for personal comprehension; publish the DOI, never the file.

## Steps

### Step 0 — Contract

**Action.** Read the contract above aloud (or write it as the first message). Confirm: which sections are in scope, what will be produced, what will not be produced, and that every output element carries a page and anchor.

**Criteria.** The contract lists outputs 1–7 before the paper is opened. No output type is added after reading begins.

### Step 1 — Boundaries

**Action.** Locate the section start and end by reading the body text, not by trusting headings, PDF bookmarks, or the table of contents. Record the page where each section begins and ends. Note where Method begins; that is the hard stop.

**Layout check (added after run A/B, failure F-1).** Before numbering, decide whether the text is single- or
multi-column. In a multi-column document, extract each column separately; a paragraph that crosses a column or a page
break is re-attached by matching its last line to its first line. Any paragraph whose start or end is still uncertain
after the re-attach is marked `inferred` until it is re-checked against the PDF.

**Observable criteria.**

- Start paragraph and end paragraph are identified by their first sentence, quoted in the inventory.
- Two readers using this step name the same start and end paragraph. If they disagree, the boundary is unresolved and marked `unverified`, not guessed.
- Page numbers are recorded per boundary, not per section as a range only.
- The layout check result (single column / multi-column, and the number of re-attached paragraphs) is written in `boundaries.md`.

### Step 2 — Paragraph inventory

**Action.** Number every paragraph in the mapped section(s) in order. For each paragraph:

- Name its rhetorical move, using the paper's own vocabulary where possible. Allowed move labels: `territory`, `gap`, `niche`, `survey`, `pivot`, `declaration`, `milestone`, plus a label coined from the text if none of these fit.
- Pick an anchor quote of 3–8 words that appears on the recorded page, verbatim or near-verbatim.

**Grain default (added after run B, failure F-5).** The default node is one paragraph: one node, one page, one anchor.
Collapse adjacent paragraphs into a single node only when (a) they run the same move, (b) neither ends on a distinct
point, and (c) the merged node has its own anchor sentence. Record every merge in `boundaries.md` as
`¶n + ¶n+1 → node k`, so a second reader can arrive at the same node count. Never merge across a paragraph that ends on
a gap or a declaration.

**Label provenance.** A move label taken from the paper's own vocabulary is `verified`; a label imported from the
template (territory, pivot, niche, …) is `inferred` unless the paragraph's first sentence does the move out loud. When
the paper's own word and the template word disagree, print both and let the paper's word stand.

**Observable criteria.**

- One inventory line per paragraph; no paragraph left blank.
- Anchor quote length: 3–8 words. A quote longer than 8 words is a summary, not an anchor.
- Node count is stable across readers: node count = paragraph count, or paragraph count minus the merges listed in `boundaries.md`.
- A node that could be replaced by "they review the literature" is too coarse; relabel it with what the paragraph actually does.

### Step 3 — Vertical map (Introduction)

**Action.** Draw the introduction's ladder. Nodes = moves; edges = the relation between them. Relation words: `narrows`, `offsets`, `documents`, `pivots`, `declares`, and others quoted or paraphrased from the text. Keep node labels short (≤ 6 words).

**Observable criteria.**

- Every node traces to one inventory line; every edge traces to a relation present in the text.
- A counter-move inside a ladder rung (limitations first, then an offset) is drawn as its own edge, not flattened into the rung.
- If the introduction does not run as a ladder, do not force one; record the actual shape in the limits list (Step 7).

### Step 4 — Landing map (Literature review)

**Action.** Draw the review as blocks. Each block → the node it lands on. The landing node is often the present study, which may not be named until later.

**Observable criteria.**

- If the landing is implicit (the block points at what is missing without naming the study), draw a dashed edge and mark the relation `inferred` in the claims table.
- Do not convert an implicit pivot into an explicit one. A dashed edge stays dashed.
- Each review block ends on a gap, a missing line of evidence, or a declaration; record which.

### Step 5 — Milestone

**Action.** Mark the research question (or equivalent closing statement) as the milestone node: everything above it exists to produce it. Verify that the edges actually point there.

**Milestone alternatives (added after run B, failure F-6).** The milestone is whichever object the sections above exist
to produce: a research question, a hypothesis set, or a stated aim. When a paper states hypotheses, the hypothesis block
is the milestone, and the count of edges reaching it is taken against the block, not against a single sentence. When a
paper previews its model in the introduction and re-derives it in the review, mark the map `two-pass` and do not draw a
single vertical ladder across the whole passage.

**Scope of the ladder rule (added in v1.2; v1.1 stated it without a span and it read as a blanket ban).** What the rule
refuses is one ladder spanning preview and re-derivation — the stretch where the argument stops narrowing and starts
laying out a model. Local narrowing inside the previewing span is still drawn: if the first paragraphs run territory →
context → population → skill, with counter-moves inside the rungs, draw that ladder over its own paragraphs, label it
`local ladder (¶a–¶b)`, and keep the milestone at the passage end. One check settles the span: does the last rung sit in or
before the paragraph that first previews the model? If the ladder runs past that paragraph, it is the refused shape.

**Observable criteria.**

- The milestone node carries its own anchor quote and page.
- Count edges that point to the milestone vs edges that do not. Report the count. Edges that do not point there are listed, not re-routed.

### Step 6 — Verification

**Action.** Walk every node and edge back to a page and an anchor quote. Apply the three-way label:

- `verified`: the node/edge is directly supported by the quoted phrase on the recorded page.
- `inferred`: the relation is implied by the text; the anchor supports it but does not state it outright. Mark the edge dashed in the map.
- `unverified`: no anchor can be found. Keep the node/edge in the table, relabelled `unverified`; do not delete it and do not quietly assert it.

**Edge gate (added after run B, failure F-7).** An edge needs a transition you can point at: a connective
(`however`, `beyond`, `as such`, `therefore`), a demonstrative that refers back, a repeated noun phrase, or a sentence
that names the relation ("Adopting action research methodology…"). Topic adjacency is not a transition. An edge resting
on adjacency alone is dashed, labelled `inferred`, and carries a note naming the sentence that comes closest to stating
it; if no sentence comes close, the edge is dropped and its absence is noted in the limits list.

**Observable criteria.**

- Report the ratio: `verified` count / total node-and-edge count, plus `inferred` and `unverified` counts.
- Report the node ratio and the edge ratio separately. A map with all nodes verified and most edges inferred is a
  diagram of adjacency, and must say so.
- No node without an anchor. No edge without a relation word quotable or paraphrasable from the text.
- An `unverified` item states what could not be anchored, in one sentence.

### Step 7 — Limits

**Action.** Report what the map cannot represent, in plain sentences. Expected non-representations: quality of evidence, citation density, sub-field disputes, how much the study actually delivers, tone, and persuasion tactics.

**Observable criteria.**

- Limits are written as sentences, not implied by silence.
- The map is not reused to make claims any of these dimensions.

## Section templates

### A. Introduction — move sequence

See `templates/introduction-moves.md`. Typical shape: narrowing ladder of territory moves, optional inside counter-move (limitation then offset), pivot to concern, declaration of the study. Apply only if the introduction actually runs this sequence.

### B. Literature review — block → landing

See `templates/review-blocks.md`. Each block surveys one line of evidence and ends pointing at what is missing or at the present study. Implicit landings stay implicit.

### C. Method — flow (boundary case)

See `templates/method-flow.md`. This skill defaults to Introduction and review; a Method flow may be mapped on request, paragraph by paragraph, but the review-landing logic does not carry over.

### D. Whole paper — relations only, no table of contents

When asked for a map spanning sections, draw relations between section-level nodes only: what each section hands to the next. Do not redraw the section-by-section catalog, do not add headings as decoration, and do not infer a relation the text does not show. Nodes are sections; edges are hand-offs (`sets up`, `answers`, `returns to`, `lacks`).

## Hard rules

- No node without an anchor. No edge without a relation word you can quote or paraphrase from the text.
- Two readers must produce the same node count from the same paper, or the map is too fine-grained.
- The map is a claim about structure, not a summary; if a node could be replaced by "they review the literature", the node is too coarse.
- Failures get reported, not repaired silently.
- Failures and unresolved items stay in the output, labelled; they are not smoothed away.

## Failure modes

- **Over-splitting.** Paragraphs cut into sentences; two readers disagree on node count. Check: node count matches inventory paragraph count.
- **Over-merging.** A block collapses into a generic "reviews literature" node. Check: node label names the specific move or line of evidence.
- **Anchorless claim.** A node or edge appears without a quoted phrase. Check: every table row has a page and a 3–8 word quote.
- **Implicit relation hardened.** A dashed `inferred` landing is redrawn as an explicit edge. Check: dashed edges remain dashed and are labelled `inferred`.
- **Summary dressed as map.** The output retells the study instead of naming moves and relations. Check: nodes are move labels, not topic sentences.
- **Headings trusted over body.** Boundaries taken from bookmarks or section titles instead of read text. Check: boundary paragraph first sentences are quoted.
- **Silent repair.** `unverified` items deleted or asserted without evidence. Check: every such item remains in the table with a one-sentence note.
- **Template forced on non-fit text.** IMRaD templates applied to an essay, review, or bibliography. Check: refusal clause below triggered before mapping.
- **Evaluation creep.** The map states whether the paper is good, novel, or well-sourced. Check: limits list carries these dimensions instead.
- **Paywalled file shared.** The source PDF attached or linked in a public artifact. Check: only the DOI appears.

### What the runs actually broke (v1.1, 3 Dec 2026)

The routine was used on two papers other than the demo paper, and the failures were kept rather than repaired. Full log
with evidence: [`runs/failures.md`](runs/failures.md).

| Failure | What happened | Where it is now handled |
|---|---|---|
| F-1 extraction and columns | `pdftotext -layout` interleaved two columns and detached gap sentences across a column and a page break | Step 1 layout check, re-attach rule |
| F-2 heading ≠ argument | a subsection headed as literature was a framework declaration, with an aim-like close | Step 2 label provenance, Step 4 "record which" rule |
| F-3 template forced | territory–gap–niche labels pressed onto a phenomenological report whose own words differ | Step 2 label provenance, widened refusal list |
| F-4 implicit pivot hardened | did not occur; dashed edges held in both runs | Step 4 unchanged, note requirement kept |
| F-5 unreproducible grain | a reader could draw one node per construct, per paragraph, or per study, and no rule settled it | Step 2 grain default and merge log |
| F-6 non-IMRaD | a hypothesis block instead of a research question; a two-pass introduction–review structure | Step 5 milestone alternatives, widened refusal list |
| F-7 pseudo-certainty | edges labelled `documents` or `feeds` rested on topic adjacency, so the map claimed a cleaner argument than the paper made | Step 6 edge gate, separate node and edge ratios |

The two failures worth carrying into any future revision are F-5 and F-7. F-5 breaks the skill's own reproducibility
rule; F-7 breaks the honesty of the artefact. Everything else is a matter of saying where the templates stop.

### What the two external runs changed (v1.2, 8 Dec 2026)

Two operators were handed the passage and v1.1 with no narration. Both produced 11 nodes and 14 edges, and both marked
the paper `two-pass` — because v1.1's Step 5 told them to. Their agreement is transfer, not discovery: the rule
reproduced itself in two new pairs of hands. The one relation that did not travel is the ladder; neither run's headline
was the narrowing, and the composition depends on that ladder being drawn somewhere.

| Failure | What happened | Where it is now handled |
|---|---|---|
| F-8 ladder read as global | F-6's rule ("do not draw a single vertical ladder over it") named no span, so a mapper could read a paper that narrows in its first three paragraphs and then previews a model as having no ladder at all | Step 5 scope clause: `local ladder (¶a–¶b)`, bounded by the preview paragraph |

The lesson is the one F-6 taught, one level down: a refusal rule has to say what it refuses *for*, or it gets applied to
the whole document.


## Applicability limits

**In scope.** Conventional empirical articles with an IMRaD-ish architecture and a discrete literature review, written in English.

**Refuse rather than force.** When any of the following applies, say the template does not fit and stop; do not adapt the steps to squeeze the paper into them:

- Humanities essay or monograph chapter built around an argument, not moves toward a question.
- Book review, commentary, editorial, or letter.
- Purely theoretical or conceptual piece with no empirical study to land on.
- Annotated bibliography or survey article whose object is the literature itself.
- Non-English text; the move labels and anchor checks are built on English academic prose.
- Paper with no review section and no equivalent block.
- **Qualitative or phenomenological report whose sections are organised by theme and framework rather than by
  moves toward a question.** Steps 1–2 still work; Steps 3–5 degrade, and the degradation has to be stated, not hidden.
- **Mixed-methods paper that states hypotheses rather than a research question, or previews its model in the
  introduction.** Map it as `two-pass` with the hypothesis block as the milestone; do not draw a single ladder.
- Request to assess quality, novelty, or contribution — this skill maps rhetoric only.
- Request to publish or redistribute a paywalled source file.

**Standing disclaimers.**

- The method maps rhetorical structure; it cannot tell the reader whether the paper is any good.
- On a paywalled paper the map is for personal comprehension; publish the DOI, not the file.
- A map that fits one sub-field's conventions may misdescribe another; when conventions differ, record the difference instead of choosing a label.
