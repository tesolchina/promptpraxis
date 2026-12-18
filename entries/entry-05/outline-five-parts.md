# Entry 05 — five-part outline (18 Dec 2026)

Working title: *Your turn: reading, judging, and remixing an AI research pipeline*

Builds on Entry 04 and Lu et al. (2026), *Nature* 651, 914–919:
https://www.nature.com/articles/s41586-026-10265-5
Repos: https://github.com/SakanaAI/AI-Scientist · https://github.com/SakanaAI/AI-Scientist-v2

Feishu planning doc: https://my.feishu.cn/docx/QvbHdqBznoYIkZxyNDMcOEW3nIc
Cadence: drafts to Traci & Breman by end Dec; publish Jan 30, 2026 (per planning doc).

## Scope note

Entry 05 is the invitation entry: it routes readers into the two open routes —
inspect and judge, then remix where they can. No new pipeline replication here;
the entry's own try-out is a small reviewer-only run that does not need a GPU.

## Status

| Part | What the reader ends up agreeing with | Status |
|---|---|---|
| 1 | The pipeline is real, but the open question for our readers is what they can do with it | Pending |
| 2 | Two routes: inspect and judge an existing paper; remix the idea on a narrow task | Pending |
| 3 | Our own small try-out: the Automated Reviewer on one paper, checked against our own reading | Pending |
| 4 | Over to readers: what to share, where, by when, and how contributions are acknowledged | Pending |
| 5 | Limits and what we do not claim: judgement, disclosure and human responsibility stay with the person | Pending |

## Part 1 — Where Entry 04 left off (problem)

- Recap Entry 04: The AI Scientist runs idea → novelty check → experiment → write-up → review; one workshop submission passed review, within clear limits.
- The system is ML-focused, compute-heavy, and built around GPUs and foundation-model APIs.
- Turn: for readers of this series — teachers, practitioners, researchers who are not ML system builders — the question is not whether to build one, but what they can inspect, judge, and borrow.

## Part 2 — Two reader routes

### Route A: Inspect and judge

- Read one example AI-generated paper from `example_papers/` in SakanaAI/AI-Scientist alongside a human-authored paper on a nearby topic.
- Run the Automated Reviewer (`review_ai_scientist/`) on an existing manuscript — the reviewer does not generate code or experiments, so it is the lowest-risk entry point.
- Compare: what does the reviewer flag as weaknesses, and where do you agree or disagree with its scores?

### Route B: Remix where you can

- Narrow ML task: take one v1 template (NanoGPT, 2D diffusion, Grokking), point it at a small well-scoped question, and read what the pipeline produces.
- Borrow the loop, not the whole system: the two ideas worth carrying across are (1) an ideation step that checks novelty against existing literature before work starts, and (2) an independent review pass that scores a draft against stated criteria. Both can be run with an ordinary agentic AI on your own subject domain.
- Platform note: instructions and prompts transfer to other agentic AI platforms; the template-free v2 pipeline itself needs Linux + NVIDIA GPU.

## Part 3 — Our own try-out (worked demonstration)

- Pick one paper: an example generated paper from the v1 repo, or one local paper already in our reading set.
- Run the reviewer-only pass; save its structured review (summary, strengths, weaknesses, scores, decision).
- Read the same paper ourselves; write down where our judgement agrees with the reviewer, where it diverges, and any claim the reviewer missed or over-weighted.
- Deposit: reviewer output, our comparison notes, and any figure (score comparison or flagged-claims list) in this entry's companion folder before publish.
- Boundary kept: this entry judges a review of a paper; it does not defend the generated paper's findings.

## Part 4 — Over to readers

- Invitation: readers share their review notes, comparison tables, or remix write-up in the series repo issue and reader folder.
- What counts: a reviewer output with your own agreement/divergence notes; a side-by-side read of one generated and one human paper; or a small remix of the ideation or review loop in your own field.
- Deadline to be set with Simon (mirror Entry 03's pattern: share by a fixed date; folder and issue updated as contributions arrive).
- Acknowledgement: readers who contribute are named in the published entry, as in Entry 03.
- Contact: to confirm with Simon whether Andy/Winnie carry the contact box, as in Entry 03.

## Part 5 — Limits and what we do not claim

- We do not recommend automating research or submitting AI-generated work without disclosure; the entry repeats the paper's ethics notes: review-system overload, credit, accountability, dangerous experiments.
- The reviewer is a judgement aid, not an authority; its scores match human averages on benchmark decisions, not expert judgement on any single paper.
- Our try-out is one paper, one reviewer run; no claim about general quality.
- Closing instruction: pick one paper, let the reviewer read it, write down two points where you agree and two where you disagree.
- Open: standfirst; one pre-rendered figure for the try-out; reader-contribution deadline; co-author box.
