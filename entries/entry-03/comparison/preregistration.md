# Pre-registration — the three-arm comparison (written before any arm was run)

**Written:** 3 December 2026, before the runs. Committed to the repository ahead of the run artefacts so that the
prediction and the decision rules carry a timestamp that the results cannot have influenced.

**Question.** What does the expert contribute that a competent prompt does not? The axis is not diagram quality. It is
**what counts as structure**.

## Design

One passage, three arms, run independently, each saved with the instruction used.

**Passage.** Jwa (2027), §1 Introduction ¶1–¶3 and §2 Literature review ¶4–¶11, p. 1–p. 3, stopping at 3. Method.
Eleven paragraphs, 1,957 words. Descriptor in [`passage.md`](passage.md); the full text stays local because the article
is paywalled.

Simon's phrase was "the same page". The passage is wider than one page on purpose: the relations under test (a block
landing on an unnamed study, a gap that arrives through feedback) live in the review, and a one-page cut would make
two of the four criteria unmeasurable. The instruction for each arm is recorded verbatim, so any narrower cut can be
re-run by someone else without redesigning the comparison.

| Arm | Input | Instruction | Reads |
|---|---|---|---|
| **A · baseline** | the passage only | "Visualise the structure of this text." Nothing else. No scholar's reading, no method, no examples. | nothing but the passage |
| **B · scholar-seeded** | the passage + Simon's narrated reading of ¶1–¶2 and the review | Simon's narration is the seed; `intro-mapper` converts it into a map, keeping every node and edge anchored | the passage, `narration.md`, `skill/SKILL.md` |
| **C · other reader** | the passage only | Read as an experienced L2-writing scholar whose attention is on agency, identity, textual ownership and intertextuality. Narrate the structural moves you see. Then apply the same skill to your own narration. | the passage, its own narration, `skill/SKILL.md`; **not** Simon's narration |

Arm C is the load-bearing one. If a different reading yields a different but still checkable map, the pipeline is
input-agnostic and the demonstration is genuine. If it yields a map that cannot be checked against the passage, the
skill is carrying one person's conclusions and the entry has to say so.

**What arm C is not.** It is a second reading produced independently of Simon's, not a named human scholar's reading.
Andy and Winnie will each run their own agent; their runs replace this arm when they exist. The substitution is stated
wherever C's result is reported.

## Scoring — relations, not appearance

| Code | Criterion | Levels |
|---|---|---|
| R1 | Unstated landing | `drawn` (a block is linked to the present study or its design without the block naming it) / `implied only` / `absent` |
| R2 | The gap, as late or flattened | `distributed` (gap points at the paragraphs where they occur) / `single gap box` (one "research gap" node) / `absent` |
| R3 | Ladder | `successive` (each rung drops scope) / `list` (a flat set of topics) / `absent` |
| R4 | Anchoring | nodes and edges carrying a page and a quote, as a ratio |
| R5 | What counts as structure | `labels` (sections, topic sentences, citation clusters) / `moves` (rhetorical relations) / `both` |
| C | Checkability | elements a second reader can verify against the passage using the descriptor, as a ratio |

Scoring is done on relations only. Colour, layout, node count and legibility are not scored, and a prettier map cannot
win a criterion.

**Scorer.** An independent agent scores the three maps from anonymised copies, using this rubric and the passage
descriptor, with a page and a quote for every score it gives. Arm labels are unmasked after scoring.

**No prompt iteration.** Each arm is run once. If an arm's output is poor, that is the finding, and it is reported.
Re-running with a better prompt would turn the comparison into a search for a difference that we already expect.

## Predictions, pre-registered

- **P1.** Arm A will rebuild what the page labels: sections, topic sentences, citation clusters, and a summary tree.
  It will not draw the unstated landing, will represent the gap as a single research-gap node (if at all), and will
  list topics rather than show successive narrowing.
- **P2.** Arm B will draw the ladder as succession, keep the limitations-then-offset counter-move as its own branch,
  and draw at least one landing edge from a review block to the present study without the block naming it.
- **P3.** Arm B will place gap points at ¶6 and ¶10 rather than in one box.
- **P4.** Arm C will produce a different map, weighted toward identity, voice and intertextuality, and it will still
  be checkable. This is the outcome that would show the pipeline is input-agnostic.
- **P5.** Arm A will anchor few elements to page and quote, because the instruction never asked it to.

## The null result, pre-registered

**If A and B converge** — if the baseline draws the landing, the late gap, and the ladder as succession — then the
entry's claim collapses: the expert would have added nothing that a competent prompt does not already produce, and
the demonstration proves nothing about expertise. In that case we report the convergence, publish arm A beside arm B,
and rewrite the entry's claim to match. We do not re-tune prompts, re-cut the passage, or re-score until a difference
appears.

**If C's map cannot be checked** — if a different reading produces a map whose elements do not resolve to a page and a
quote — then the skill is not extracting structure from the text but restating one reader's conclusions in diagram
form. That is reported as the finding, and the skill's failure modes gain an entry saying so.

**If all three converge on the same relations and all are checkable**, the honest reading is that the passage is
strongly signposted and the demonstration works as an audit rather than as a discovery. Reported either way.

## Fixed before the runs

- The passage, the eleven paragraphs, and the page ranges.
- The four relation criteria and the checkability ratio.
- One instruction per arm, recorded verbatim.
- One scorer, scoring from anonymised copies.
- The decision rules above, including both null results.
