# Entry 04 — outline v3 (walkthrough 24 Dec 2026, revised)

## Sources

- Lu, C. et al. (2026). Towards end-to-end automation of AI research. *Nature*, 651, 914–919. https://www.nature.com/articles/s41586-026-10265-5
- Code v1: https://github.com/SakanaAI/AI-Scientist (template-based, with Automated Reviewer); Apache 2.0
- Code v2: https://github.com/SakanaAI/AI-Scientist-v2 (template-free, agentic tree search); Apache 2.0
- Gibney, E. (2026, 13 Feb). How AI slop is causing a crisis in computer science. *Nature News*. https://www.nature.com/articles/d41586-025-03967-9
- Walkthrough recording (Simon): transcript at `notes/zoom-walkthrough-2026-12-24.vtt`; MP4/metadata archived in `recordings/2026-12-24-entry04-walkthrough/`
- Feishu draft: https://my.feishu.cn/docx/NC4Ud7RvRoUEwJxh80hcxsWlnIf
- Code pass verified against shallow clones of both repos on 24 Dec 2026.

## What v3 changes from v2

1. Our own code run is promoted from "smallest slice" to a dedicated hands-on Part: clone → map inputs → run a defined slice → produce a written run report (config, stage outputs, figures, blockers).
2. A visual is planned for nearly every part; the inventory is at the end of this outline.
3. The code pass now distinguishes v1 (template-based) and v2 (template-free tree search), verified against the cloned trees.

## Audience and through-line

- Readers have no CS/AI background. Entries 01–03 each handed the agent one bounded task; this entry follows a system that claims the whole research lifecycle.
- Entry 04 stays on machine learning / CS. Cross-field transfer (biology, chemistry, humanities) and the reader invitation are Entry 05's case.

## Part 1 · From bounded tasks to the whole lifecycle

- Recap Entries 01–03 briefly: one bounded task each — an artefact from plain sentences; a rebuilt feed and reference manager; a reading routine taught to an agent and applied at scale, with the human still judging each result.
- The bigger claim: a system that proposes an idea, checks it against the literature, runs the experiment, writes the manuscript, and reviews the result.
- What this entry covers: a plain-language reading of the Nature paper, then our own operational look at the open code. What it leaves to Entry 05: whether the pipeline travels to other fields, and the reader invitation.
- **Visual V1:** two-column comparison — three bounded-task cards (Entries 01–03) on one side, a lifecycle arrow (idea → novelty check → experiment → manuscript → review) on the other.

## Part 2 · The paper in plain terms

- **Background arc:** before the LLM, AI helped narrow tasks on fixed, pre-connected datasets; foundation models widened the role to generating hypotheses, literature reviews and experiment code. Individual stages were automated separately, but an autonomous system covering the whole lifecycle from conception to publication remained out of reach.
- **Contribution:** piece components that already existed into one autonomous pipeline.
- **Pipeline at a glance:** our own redrawn diagram — three modules, ideation, experimentation and write-up, with a review box at the end. Do not reuse the paper's Fig. 1a directly; it is copyrighted.
- **Four phases:**
  1. **Ideation** — iteratively grow an archive of high-level research directions and hypotheses inside a user-specified ML subfield; each direction carries a title, the reasoning behind it, why it is worth pursuing, and a proposed experimental plan; ideas are filtered against the literature (Semantic Scholar API; OpenAlex noted as an alternative to check).
  2. **Experimentation** — execute the proposed experiments and visualise results for the write-up.
  3. **Write-up** — produce a concise manuscript in the standard ML conference-paper style.
  4. **Review** — the generated manuscript goes through the automated reviewer.
- **Stated scope limit:** the work is set in machine learning because experiments run entirely on a computer; there is no lab work for the AI to do. The experimentation module is field-specific; ideation and write-up remain relevant to readers in other fields.
- **Visuals:**
  - **V2:** redrawn three-module pipeline (ideation → experimentation → write-up, review at the end).
  - **V3:** four-phase flow diagram, inputs and outputs labelled per phase.
  - **V4:** transferability diagram — which modules travel to non-CS fields, which stay in ML.

## Part 3 · What the system reports as evidence

- **Automated reviewer:** the central challenge is judging scientific output at scale. The reviewer was first checked against real human-generated papers; it predicts conference acceptance decisions on par with human reviewers.
- **Ablations:** performance changes with test-time compute scale and with the quality of the underlying foundation model — more compute and a stronger base model produce better papers, and future versions should improve as models improve. Report this as the authors' finding; it is not the focus of our entry.
- **Real-world test:** generated manuscripts were submitted to a workshop with human reviewers; one cleared the average workshop acceptance threshold. The workshop bar is lower but non-trivial. Place this in the wider "AI slop" context, citing the Gibney Nature News piece.
- Keep these as the authors' reported results; our own code-level check sits in Part 4.
- **Visuals:**
  - **V5:** reviewer calibration — AI reviewer vs human reviewers on acceptance prediction.
  - **V6:** two ablation sketches (test-time compute; base-model quality).
  - **V7:** venue-bar ladder — top-tier conference → workshop; mark where the generated paper landed.

## Part 4 · Our hands-on pass: clone, run, report

- **Two repos:**
  - v1 AI-Scientist: template-based; provided templates NanoGPT, 2D Diffusion, Grokking; stages `generate_ideas → perform_experiments → perform_writeup → perform_review`; reviewer code plus an ICLR/OpenReview benchmark.
  - v2 AI-Scientist-v2: template-free; progressive agentic tree search guided by an experiment manager agent; entry point `launch_scientist_bfts.py` with `bfts_config.yaml`.
- **Our pass:** clone; locate the entry point and stage order; read the reviewer prompts and its benchmark against OpenReview/ICLR decisions; inspect templates and `example_papers/`; identify the expected inputs — template/subfield, base model and provider API key, novelty engine, number of ideas, GPUs.
- **Run report deliverable:** a separate written report (doc or HTML) recording — environment and sandbox; exact config and inputs; each stage's output; figures/screenshots produced; where it blocks; what a full run would still need. No wet-lab ground truth is sent to the model.
- **Safety boundary:** the codebase executes LLM-written code, may use potentially dangerous packages, uncontrolled web access, and spawn processes; run it in a restricted container, and state this boundary in the entry.
- **Open starting point:** choose an open or upcoming venue (OpenReview or an upcoming conference), let the agent propose ideas against it, and aim toward a full replication; decide the scope before review.
- **Visuals:**
  - **V8:** repo/entry-point map and stage call graph, drawn from the cloned trees.
  - **V9:** our run-report dashboard — config card, stage outputs, figures, blockers; screenshots from our own run.

## Part 5 · Bridge to Entry 05

- Entry 04 does not judge whether the pipeline travels to biology, chemistry or the humanities; that is Entry 05's case.
- Reader invitation is deferred: reviewer-only check on one manuscript; a read of one generated paper against a human one; a small remix of one loop in the reader's own subject.
- Series rule held throughout: the agent reasons and arranges; the source supplies the facts; the person judges.

## Visual inventory

| ID | Part | Visual | Type | Source / status |
| --- | --- | --- | --- | --- |
| V1 | 1 | Bounded-task cards vs lifecycle arrow | Diagram | To draw |
| V2 | 2 | Three-module pipeline | Redrawn diagram | To draw (no copied figure) |
| V3 | 2 | Four-phase flow, inputs/outputs | Flow diagram | To draw |
| V4 | 2 | Module transferability (travel vs stay) | Diagram | To draw |
| V5 | 3 | Reviewer calibration (AI vs human) | Chart | From the paper |
| V6 | 3 | Ablation sketches (compute, base model) | Chart / sketch | From the paper |
| V7 | 3 | Venue-bar ladder | Diagram | To draw |
| V8 | 4 | Repo / entry-point call graph | Call graph | From cloned repos |
| V9 | 4 | Our run-report dashboard | Screenshots / figures | From our own run |

## Open items before review (31 Dec 2026)

- Decide our run scope: full replication vs reviewer-only or single-stage slice; pick the starting subfield and venue.
- Confirm provider/model and API access for the run; set up the sandbox/container.
- Redraw V2, V3, V4, V7 ourselves; no copied figure.
- Verify citation metadata: Lu et al. pages and the Gibney Nature News item.
- The old 18 Dec draft's biology Part 5 and appendix move to Entry 05 materials; remove from the Entry 04 body.
- Confirm guest authors (Andy / Winnie) and finish the standfirst.
