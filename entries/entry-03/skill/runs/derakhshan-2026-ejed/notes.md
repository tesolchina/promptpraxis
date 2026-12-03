# Run notes — Derakhshan et al. (2026), EJED

Routine applied: `intro-mapper` v1, steps 0–7 of `work/spec/skill-spec.md`. No extra step was added; deviations from the routine are recorded below rather than repaired.

## Paper in one line

Phenomenological study of Spanish EFL teachers' perceptions of AI in pedagogical decision-making; social constructivism + TAM; RQ1 only. Paywalled, DOI 10.1111/ejed.70639.

## Where the routine ran smoothly

- **Step 1 Boundaries:** printed section headings ("1 | Introduction", "2.1", "2.2", "2.3", "3 | Method") were present and matched the argument's actual turns. Boundaries could be confirmed against the page, not just the bookmark.
- **Step 2 Inventory:** every paragraph carried an identifiable survey/declaration/gap move and a short anchor quote; all 13 anchors were located on the cited PDF page.
- **Step 5 Milestone:** RQ1 is explicitly named in §1 ("The study is guided by the following research question (RQ)"), so the milestone node is unambiguous.
- **Step 6 Verification:** no unverified anchors; the two inferred rows are marked, not silently asserted.

## Where it stuck, and what was done

1. **Two-column paragraph attachment (Step 1).** `pdftotext -layout` interleaves left and right columns row by row, and does not mark where a paragraph continues across the column gutter. The intro paragraphs live in the left column; the review in the right. A paragraph that crosses columns (e.g. A-L5's tail onto PDF p.3 right col) had to be re-attached by hand. This is a layout workaround the 7-step routine does not describe. **Deviation:** manual column re-attachment; the alternative count (gap sentence as its own paragraph) is left open in boundaries.md, not resolved by fiat.
2. **Framework paragraphs do not fit the review/landing template (Step 4).** §2.3 (A-L6, A-L7, A-L8) declares two theories and synthesizes them; these are not literature-survey blocks and do not "land on" a study node the way Step 4 expects. **Decision taken:** refused to force a survey→landing edge onto L6–L8; their edges are framework complementarity edges only. The refusal is recorded as a finding (see failures.md F-A3).
3. **Phenomenological rhetoric vs. CARS labels (Step 2).** The paper is organized by theme and framework, not by territory–gap–niche. Labels such as "territory" and "pivot" are routine vocabulary imposed on the prose; the paper's own words are "line of inquiry", "underexamined construct", "gap". Move labels on 2 rows had to be marked inferred rather than verified.
4. **Implicit landings.** Review blocks A-L2, A-L3, A-L4, A-L5 do not name the present study where they land; the connection to the gap is inferable only at the end of §2.2 and again in A-L9. Dashed edges were used per Step 4; none was upgraded to an explicit pivot.
5. **Milestone reach-back.** The demo paper's milestone absorbed every earlier block; here the review's edges point to A-L9 (restated gap + aim), not cleanly back to RQ1. The map does not claim the review feeds RQ1 directly.

## Routine steps not satisfiable as written

- **Step 4 landing map** assumes review blocks land on study nodes; the framework sub-section has no such landing.
- **Step 5** assumes a research question as milestone; this paper does have one, but the review-side evidence for the RQ is thin.

## What the map cannot represent (Step 7 limits)

- Quality or strength of the cited evidence; citation density; disputes between reviewed studies.
- Whether the phenomenological design actually answers RQ1; the map records rhetoric only.
- Sample, method fit, or any evaluative judgment about the paper.
