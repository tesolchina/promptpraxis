# Entry 04 — outline v2 (Zoom walkthrough, 24 Dec 2026)

Sources:
- Lu, C. et al. (2026). Towards end-to-end automation of AI research. *Nature*, 651, 914–919. https://www.nature.com/articles/s41586-026-10265-5
- Code: https://github.com/SakanaAI/AI-Scientist (template-based, with Automated Reviewer) and https://github.com/SakanaAI/AI-Scientist-v2 (template-free, tree search); Apache 2.0
- Gibney, E. (2026, 13 Feb). How AI slop is causing a crisis in computer science. *Nature News*. https://www.nature.com/articles/d41586-025-03967-9
- Walkthrough recording (Simon): Zoom share link, transcript archived at `notes/zoom-walkthrough-2026-12-24.vtt`
- Feishu draft: https://my.feishu.cn/docx/NC4Ud7RvRoUEwJxh80hcxsWlnIf

## How v2 differs from the 18 Dec draft

1. Entry 04 speaks to readers without a CS/AI background — introduce the paper first, then look at the code at an operational level.
2. The cross-discipline transfer case (biology/chemistry) moves to Entry 05; it does not stay in the Entry 04 body.
3. Our own code exposure goes beyond reading without running: clone the repos, trace the expected inputs, and run the smallest feasible slice. A full replication is the stated open goal; the starting point is still to be decided.

Standfirst: pending. One sentence connecting to the series through-line: Entries 01–03 each handed one bounded task to an agent; this entry looks at a system that claims the whole research lifecycle.

## Part 1 · From bounded tasks to the whole lifecycle

- Recap Entries 01–03 briefly: one bounded task each — an artefact from plain sentences; a rebuilt feed and reference manager; a written reading routine taught to an agent and applied at scale, with the human still judging each result.
- The bigger claim: a system that proposes an idea, checks it against the literature, runs the experiment, writes the manuscript, and reviews the result.
- What this entry covers: a plain-language reading of the Nature paper, then our own operational look at the open code. What it leaves to Entry 05: whether the pipeline travels to other fields, and the reader invitation.
- Audience framing: no CS or AI background assumed.

## Part 2 · The paper in plain terms

- **Background arc:** before the LLM, AI helped narrow tasks on fixed datasets; foundation models widened the role to generating hypotheses, literature reviews and experiment code. Individual stages were automated separately, but an autonomous system covering the whole lifecycle from conception to publication remained out of reach.
- **Contribution:** piece together components that already existed into one autonomous pipeline.
- **Pipeline at a glance:** our own redrawn diagram — three modules, ideation, experimentation and write-up, with a review box at the end. Do not reuse the paper's Fig. 1a directly; it is copyrighted.
- **Four phases:**
  1. Ideation — iteratively grow an archive of high-level research directions and hypotheses inside a user-specified ML subfield; each direction carries a title, the reasoning behind it, why it is worth pursuing, and a proposed experimental plan; ideas are filtered against the literature (Semantic Scholar API; OpenAlex noted as an alternative to check).
  2. Experimentation — execute the proposed experiments and visualise results for the write-up.
  3. Write-up — produce a concise manuscript in the standard ML conference-paper style.
  4. Review — the generated manuscript goes through the automated reviewer.
- **Stated scope limit:** the work is set in machine learning because experiments run entirely on a computer; there is no lab work for the AI to do. The experimentation module is field-specific; ideation and write-up remain relevant to readers in other fields.

## Part 3 · What the system reports as evidence

- **Automated reviewer:** the central challenge is judging scientific output at scale. The reviewer was first checked against real human-generated papers; it predicts conference acceptance decisions on par with human reviewers.
- **Ablations:** performance changes with test-time compute scale and with the quality of the underlying foundation model — more compute and a stronger base model produce better papers, and future versions should improve as models improve. Report this as the authors' finding; it is not the focus of our entry.
- **Real-world test:** generated manuscripts were submitted to a workshop with human reviewers; one cleared the average workshop acceptance threshold. The workshop bar is lower but non-trivial. Place this in the wider "AI slop" context, citing the Gibney Nature News piece.
- Keep these as the authors' reported results; our own code-level check sits in Part 4.

## Part 4 · Looking at the code, operationally

- **Repos:** AI-Scientist (template-based, plus the Automated Reviewer) and AI-Scientist-v2 (template-free, tree search); both Apache 2.0.
- **Our pass:** clone the repos; locate the entry point and stage order (`launch_scientist.py` / `launch_scientist_bfts.py`); read the reviewer prompts and its benchmark against OpenReview decisions; inspect the templates and `example_papers/`; identify the expected inputs — subfield, model and API keys, compute budget.
- **Safety boundary:** the pipeline executes code written by a language model, with web access and spawned processes; run it in a restricted container. State this boundary in the entry.
- **Our own run:** the smallest feasible slice we can actually complete; record what runs, what blocks, and what inputs it needs. The Nature paper itself is already well written and well organised — our contribution is the operational detail, not a re-explanation.
- **Open starting point:** choose an open or upcoming venue (OpenReview or an upcoming conference), let the agent propose ideas against it, and aim toward a full replication; decide the scope before review.

## Part 5 · Bridge to Entry 05

- Entry 04 does not judge whether the pipeline travels to biology, chemistry or the humanities; that is Entry 05's case.
- Reader invitation is deferred: reviewer-only check on one manuscript; a read of one generated paper against a human one; a small remix of one loop in the reader's own subject.
- Series rule held throughout: the agent reasons and arranges; the source supplies the facts; the person judges.

## Open items before review (31 Dec 2026)

- Redraw the three-module pipeline figure ourselves (no copied figure).
- Decide our run scope: full replication vs reviewer-only or single-stage slice; pick the starting subfield and venue.
- Verify citation metadata: Lu et al. pages and the Gibney Nature News item.
- The old 18 Dec draft's biology Part 5 and appendix move to Entry 05 materials; remove from the Entry 04 body.
- Confirm guest authors (Andy / Winnie) and finish the standfirst.
