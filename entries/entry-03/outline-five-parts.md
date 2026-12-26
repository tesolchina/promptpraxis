# Entry 03 — five-part outline (14 Dec 2026)

Supersedes the seven-part split in the drafting home. The older bullets stay as
the evidence source. Bullets first, prose second; one claim, one anchor.

Mirror draft: https://my.feishu.cn/docx/MGatdT5w1ozqJ4xHl9LcfO7OnGc
Drafting home: https://my.feishu.cn/docx/NLFVdFIALot3sjxFqLmcu4ofn1d

## Status

| Part | What the reader ends up agreeing with | Status |
|---|---|---|
| 1 | Step 3 stops at advice; the entry fills the reading gap by demonstration | Drafted (mirror, 3 paragraphs) |
| 2 | A one-off summary keeps the human out of the loop and cannot scale; the alternative is teaching the AI a written reading routine | In progress — opening paragraph on the two limitations written |
| 3 | Run on one paper the routine produces a checkable map; two reader paths (chatbot prompt / agent skill file) let readers try it | Pending |
| 4 | Practical route: four relations, intro-only start, self-check against the sentence, limits published with the map | Pending |
| 5 | Close on an instruction, not a summary; the reader picks one paper and three paragraphs | Pending |

## Part 1 — How can agentic AI help us read journal articles (problem)

- Recap Entry 02: agentic mini apps replaced off-the-shelf Zotero/Feedly for
  steps 1–2. — Entry 02 draft; mirror Part 1 ¶1.
- Gosztyla step 3 is the actual reading; her answer is time and workflow
  habits, written pre-LLM. — Gosztyla (2022), doi:10.1038/d41586-022-01878-7.
- GenAI can simulate language comprehension and generate human-like text; this
  entry explores how agentic AI helps read more papers efficiently. — mirror
  Part 1 ¶3.
- Open: standfirst still pending; working title "Leverage agentic AI to read
  journal articles at scale, with a focus on the Introduction section" (per Traci, 26 Dec).

## Part 2 — Teaching AI to read journal articles through skill development (solution, not hands-on)

- Written opening: sending an article to an LLM for a summary has two limits —
  (1) human not in the loop, the LLM decides how to read; (2) one article at a
  time, cannot scale to ~100 papers. — mirror Part 2 ¶1.
- Turn: do not delegate the reading; show the AI our reading route. The
  agent's two strengths: learn from what we show it; repeat the same work
  efficiently at scale. — transcript ¶3–4.
- How we taught: video-recorded the reading/commentary on one paper (Jwa 2027,
  JSLW 75:101387); PDF + recording + video script to the AI; it distills a
  written routine. — draft-en §3; transcript ¶5.
- Tacit know-how travels by apprenticeship and often stays unwritten; an AI
  cannot access the unsaid record, so it must be put in writing black and
  white. — draft-en §3; transcript ¶6.
- Skill = written routine, not a smarter model: contract, steps, outputs,
  checks written before the reading starts and held mid-read. — skill/SKILL.md;
  draft-en §4.
- Routine properties: produces a checkable object; refuses out of scope instead
  of guessing; revised visibly when evidence breaks it (v1.1 four rules;
  v1.2 ladder scope). — skill/SKILL.md change log; draft-en §4.
- Refusal list: humanities essays, book reviews, purely theoretical pieces,
  annotated bibliographies, non-English texts, papers with no discrete review,
  theme-organised qualitative reports, mixed-methods papers that state
  hypotheses, any "is this paper good" request. — skill/SKILL.md applicability.
- Transfer note: the demonstration itself does not travel; the techniques
  carried across at meta level do. Matters for students too. — draft-en §4;
  transcript ¶7.
- Series rule planted here, collected in Part 5: agent reasons and arranges;
  paper supplies the facts; person judges.
- Pending artefacts: human-facing skill write-up; external AI critical review;
  bilingual annotated page.

## Part 3 — Apply the skills to read more journal articles: comparing chatbot and agent (hands-on)

### 3a Demonstration evidence, one paper

- Scope: Jwa mapped over Introduction ¶1–¶3 and Literature review ¶4–¶11;
  Method not mapped. DOI only in public text. — demo/claims-check.md count note.
- Arm A baseline: 63 nodes; 14/63 locatable from descriptor alone; 10/63 edges
  anchored on diagram alone; kept 44 essays / 12 weeks / 116 students; no
  ladder; gap at ¶6, ¶7, ¶10. — comparison/results.md §4; scores.md.
- Arm B + narration + skill: 13 nodes, 17 edges; 13/13 nodes, 9/17 edges
  verified with anchor table; 5 dashed implicit landings; local ladder ¶1–¶3;
  two-pass overall. — results.md R4; arm-b/.
- Arm C second in-house reader: 11 nodes, 15 edges; 11/11 nodes, 10/15 edges
  verified; different structure, still checkable. — results.md §3.
- Arm D Andy, outside, skill v1.1, no narration: 11 nodes, 14 edges; 10/14
  verified, 4 inferred, 0 unverified. — comparison/arm-d-andy/README.md.
- Arm E Winnie: reported 8/14 verified; package stays private, not locally
  checked; reported only. — results.md note; draft-en §5.
- Unregistered probe: baseline given the four criteria closed most of the gap;
  never independently scored; kept separate. — results.md correction note.
- Claim the evidence supports: a competent prompt finds the parts; the reader
  supplies relations and anchors them to page and quote. Not "expert beats
  prompt". — results.md §3/§5.
- Qualification: D and E ran through the skill, so agreement is the skill
  reproducing itself in new hands (transfer), not two independent discoveries.
- Figures: Fig 1 skill map; Fig 2 local ladder ¶1–¶3; Fig 3 combined
  two-pass overview. Two-column embed (paper text left, map right) pending. —
  demo/*.svg; transcript ¶9.

### 3b Two further test papers, runs deposited 16 Dec 2026

- Jiang, Wang, Dong & Liu (2026), *Journal of English for Academic Purposes*,
  81, 101683. DOI 10.1016/j.jeap.2026.101683. Run:
  `skill/runs/jiang-2026-jeap/` — 9 nodes, 9/9 verified, 7/7 edges verified.
- Dong, Wang & Li (2026), *Linguistics and Education*, 93, 101542. DOI
  10.1016/j.linged.2026.101542. Run: `skill/runs/dong-2026-linged/` —
  16 nodes, 16/16 verified, 12/14 edges verified, 2 inferred dashed.
- Both papers list S. Wang as co-author; their results must not be presented as
  independent third-party validation of the skill.
- Results section fills after the runs; no outcome numbers reported here.

### 3c Two reader paths

- Path A chatbot: copy our prompt, share one paper, compare output to
  expectation; repeat by hand for as many papers as wanted; for readers who
  want to see what the AI does. — transcript ¶10; draft-en §11.
- Path B agent: point an agent at the skill file; it reads the link and runs the
  workflow; reader still chooses which PDFs go in. — transcript ¶11; draft-en §10.
- Outcomes shared in issue #31.
- Pending: second sample paper; prompt file for the chatbot path.

## Part 4 — Practical guidance on how to do it

- Four relations, not a template: unstated landing; gap arriving through
  evidence; ladder as succession; anchors. Name them before opening the paper.
  — comparison/preregistration.md, commit 0a7a349.
- Start with the introduction only; three paragraphs enough to see whether the
  paper narrows, enough to stop if it does not. — skill/SKILL.md default scope.
- Mark your own narration, then check: write what each paragraph does; find the
  sentence that licenses each claim. — demo/claims-check.md table (b).
- Publish the limits with the map; a map without limits reads as a verdict. —
  demo/README.md "What these maps do NOT show".
- What the map refuses: soundness, sample size, whether the finding travels;
  evidence quality, citation density, sub-field disputes, tone, persuasion
  tactics. — draft-en §6.
- Honesty conventions: anchored node = lookup; inferred edge dashed; never
  upgrade dashed because it felt right. — demo/review-map.mmd; results.md §3.
- Two failures to expect: tidier argument than the paper made (edge gate, F-7);
  wrong grain (default fixed, merges logged, F-5). — skill/SKILL.md failure log.
- Applicability / refusal list repeats here as the reader's self-check.

## Part 5 — Concluding remarks

- Close on an instruction, not a summary: open one paper, read three intro
  paragraphs, write down what each does, find the sentence that says so. —
  draft-en §11.
- Series rule restated once: agent reasons and arranges; paper supplies the
  facts; person judges.
- What comes next: later stage takes the reader's own PDF in the browser —
  next entry's job. — transcript ¶12.
- Entry's own limits, stated once: machine-readable routine shown only;
  human-facing write-up and external AI review pending; two further runs
  deposited (`jiang-2026-jeap`, `dong-2026-linged`), results write-up pending;
  bilingual annotated page pending.

## Progress tracker

- [x] Part 1 prose settled
- [ ] Part 2 remaining bullets turned to prose (in progress: two-limitations
      paragraph + teach-the-route paragraph written; rest pending)
- [ ] Part 3 demonstration table + two paths drafted
- [ ] Part 4 guidance checklist drafted
- [ ] Part 5 close drafted
