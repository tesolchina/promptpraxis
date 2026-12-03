# Three arms on one passage — results

**Run:** 3 December 2026, after the pre-registration in commit `0a7a349`. Passage and scoring rules as registered. Scored
blind from anonymised copies; the unmasking key is at the end of [`scores.md`](scores.md).

## What was run

| Arm | What the runner was given | Artefacts |
|---|---|---|
| **A** · baseline | the passage and one instruction, "visualise the structure of this text" | [`arm-a-clean/`](arm-a-clean/) |
| **B** · scholar-seeded | the passage, Simon's narrated reading, and the `intro-mapper` skill | [`arm-b/`](arm-b/) |
| **C** · other reader | the passage and a stance (agency, identity, textual ownership, intertextuality), then the same skill applied to that reader's own narration | [`arm-c/`](arm-c/) |

**A correction to the first run, recorded rather than hidden.** The first baseline run was given the four scoring
criteria inside its own self-check instruction, so it was not a baseline at all. It is kept in [`arm-a/`](arm-a/)
and reported below as a separate, unregistered probe. `arm-a-clean/` is the registered arm A.

## Scores

| Code | Criterion | A (baseline) | B (scholar-seeded) | C (other reader) |
|---|---|---|---|---|
| R1 | Unstated landing on the present study | implied only | drawn (5 edges) | drawn (3 edges + two-pass) |
| R2 | Gap: distributed or one box | distributed | distributed | distributed |
| R3 | Ladder as successive narrowing | list | successive | list |
| R4 | Anchoring, map only | 14/63 nodes, 10/63 edges | 0/13 nodes, 3/17 edges | 0/11 nodes, 6/15 edges |
| R4 | Anchoring, map + companion table | 63/63 (49 inherited, no row anchor) | 13/13 nodes, 9/17 edges verified | 11/11 nodes, 10/15 edges verified |
| R5 | What counts as structure | labels | moves | moves |
| C | Checkability by a second reader | 14/63 from the descriptor alone | 13/13 with the anchor table | 11/11 with the anchor table |

Full evidence, cell by cell, with page and node id: [`scores.md`](scores.md).

## What the comparison shows

**1. The pre-registered null did not occur on R1 or R3, and it did occur on R2.** The baseline did not draw a landing
from any review block that fails to name the study: its only review-to-study edge runs out of ¶10, the paragraph that
states the gap outright. It did not draw the ladder as narrowing either; its introduction is three paragraph boxes
joined by "carries hopes forward" and "concerns motivate the study", which are topic continuations, not scope drops.
On the gap it matched the expert arms: it placed gap material at ¶6, ¶7 and ¶10 as separate content nodes. So the
"late gap" is not evidence of expertise. The gap sentences are on the page; anyone competent enough to read them can
put them in a diagram. The relations around the gap are what separate the arms.

**2. On R2 the prediction was wrong and the criterion was too weak.** R2 asked "distributed or one box", and a
claim tree distributes automatically, because the gaps sit in different paragraphs. It should have asked whether the
gap is drawn *as arriving through a line of evidence* — an edge from the block that produced it — rather than as a
statement located in a paragraph. That is the relation the expert arms drew and the baseline did not.

**3. Arm C is the load-bearing result, and it held.** A reader who never saw Simon's narration produced a different
map, weighted toward agency as a thread running from ¶2 through ¶7 and ¶9 to the ¶11 aim, with intertextuality kept as
its own theoretical move, and with the passage read as two-pass — the model previewed at ¶3 and re-declared at ¶11.
Every node locates to a paragraph, six edges quote a connective verbatim, and the implicit landings stay dashed. A
different reading, differently structured, still checkable. The pipeline is input-agnostic at one remove.

**4. The baseline is not worse at everything.** It decomposes claims finer than either expert arm (63 nodes against
13 and 11), it copies quoted phrases into its node labels, and it keeps the effects studies' samples and durations
(44 essays, 12 weeks, 116 students). An expert arm that maps moves loses that. The two artefacts answer different
questions, and a reader who needs the numbers should not use the move map.

**5. Anchoring is a design decision, not a competence marker.** Scored on the diagram alone, B and C look unanchored
because their anchors live in a companion table; scored on the whole artefact set, they are 13/13 and 11/11 while the
baseline's 49 content nodes inherit a page from a parent heading with no row-level anchor. My first blind pass omitted
the companion tables and reversed the order. The rubric said "a page and a quote", not "inside the diagram"; the
scoring instruction, not the arms, was at fault. Both readings are reported.

**6. Naming the criteria closed most of the gap — the unregistered probe.** The first baseline, given the four
criteria, produced a three-rung ladder, three distributed gap points, and five dashed implicit landings. Whatever the
expert supplied in arm B, a competent model supplied most of it once told what to look for. This is the strongest
claim the material supports, and it is not the one the entry was going to make.

## What this changes for the entry

The claim is not "an expert sees structure that a competent prompt cannot". It is narrower and more useful:
**a competent prompt can find the parts; the expert supplies the relations and pays for them with anchors.** The four
relations, named in advance, are the transferable part of the skill. The entry's demonstration therefore has to show
the relations being named and checked, not a diagram being admired. The workshop block changes with it: the reader is
given the four relations and told to check their own map against them, rather than told to watch an expert work.

## What remains unresolved

- Arm C is a second reading produced in-house, not a named human scholar's. Andy's and Winnie's runs replace it, and
  the substitution has to be stated wherever C is cited.
- One passage, one scorer, one run per arm. No arm was repeated, by design; the pre-registration forbids re-tuning.
- R4 cannot be scored from a diagram alone. Any future comparison has to fix the artefact boundary before scoring,
  not after.
- The baseline's 63-node depth may be an effect of passage length rather than of competence; a shorter passage would
  test that, and would be a different experiment.
- The probe in `arm-a/` was never independently scored. Its numbers are its own self-report and are marked as such.

## Reproduction

Answers to "what was the passage", "what was each instruction", "what did each arm produce" are in
[`passage.md`](passage.md), each arm's `prompt.md`, and each arm's `map.mmd` with `map.svg`. All three arms were run on
the same eleven paragraphs and rendered with the same Mermaid CLI. A reader with legitimate access to the article can
re-run any arm from these files without the PDF in hand.
