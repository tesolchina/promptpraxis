# Run notes — Dong et al. (2026), LingEd 93:101542

Routine applied: `intro-mapper` v1.2, steps 0–7. No extra step was added; deviations are recorded rather than repaired.

## Paper in one line

Design-and-deployment study of system-level customized GenAI chatbots for ERPP genre analysis and annotation; DEER framework, four instructional stages, eleven doctoral students; two RQs (engagement as dialogic model; customization strategies). CC BY-NC; DOI 10.1016/j.linged.2026.101542.

## Where the routine ran smoothly

- **Step 1 Boundaries:** printed headings ("1. Introduction", "2.1", "2.2", "2.3", "3. Method") locate the sections; the Method hard stop sits below the RQ block on p.3.
- **Step 2 Inventory:** every paragraph carries an identifiable territory/survey/gap/declaration move and a 3–8 word anchor; all sixteen anchors located on the cited page.
- **Step 5 Milestone:** RQ1/RQ2 are explicitly named ("our study addresses the following research questions"); the milestone node is unambiguous.
- **Step 6 Verification:** no unverified anchors; the two inferred edges are kept dashed and named in `inventory.md`.

## Where it stuck, and what was done

1. **Two-column extraction (Step 1, F-1 class).** `pdftotext -layout` interleaves left and right columns row by row; paragraph order was re-attached against `pdftotext -raw` reading order before numbering. L6 crosses p.2→p.3; re-attached by opening sentence to tail.
2. **Framework/definition material inside review blocks (Step 4).** L5 carries platform constraints and a chat-history access gap alongside the system-level direction; these are not survey→landing blocks. Their edges are context edges, not landing edges.
3. **Implicit landing held (Step 4).** L6 reviews three customization studies and closes on commercial-platform limits; it does not name the present study at that point. The connection to L10 is drawn dashed, not hardened into an explicit pivot.
4. **Co-authorship context.** Simon Wang is a co-author on this paper. The run maps rhetoric only; the blog entry must not present this paper's results as independent third-party validation of the skill.

## Routine steps not satisfiable as written

- None for this paper; the IMRaD-ish structure fits the routine.

## What the map cannot represent (Step 7 limits)

- Whether the chatbot improved genre knowledge, annotation accuracy, or student engagement; the map does not read the results section.
- Evidence quality, sample size, transfer to other ERPP contexts, citation density, or persuasion tactics.
- Pedagogical soundness of the DEER workflow; the map claims structure only.
