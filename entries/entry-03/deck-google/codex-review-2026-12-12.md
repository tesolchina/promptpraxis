# Codex independent review — Entry 03 Google Slides deck, 12 Dec 2026

<!-- codex-run: engine=codex-cli 0.139.0 | agent=Codex (headless, doubao-invoked) | provider=deepseek | model=deepseek-chat | tokens=73172 total | wall=175s | at=2026-12-12 16:54 HKT | session=01a26973-52f2-7071-9ba3-c8c24dc825a3 | sandbox=read-only -->

**Scope.** Read-only review of the live 12-slide deck dump (`live-deck-2026-12-12.md`) against the listed repo evidence. Findings are Codex's independent read; Doubao has not re-verified each claim.

**Run history.**
1. cheaperinf / claude-opus-4.7 — failed: HTTP 402, insufficient wallet balance.
2. deepseek / deepseek-chat, unrestricted read — timed out at 300s after opening large SVG artefacts; no verdict.
3. deepseek / deepseek-chat, restricted file list (below) — completed, this review.

**Evidence files allowed:** `deck-google/live-deck-2026-12-12.md`, `deck-google/README.md`, `slides-outline.md`, `deck-minimal.md`, `bullets-3-4-6-7.md`, `outline-en.md`, `SHIP.md`, `demo/claims-check.md`, `demo/README.md`, `comparison/results.md`, `comparison/README.md`, `comparison/scores.md`, `skill/SKILL.md`.

---

**Claims**
1. S1 · Title · NOTE · claim: VERIFIED — author credits appear in `deck-google/live-deck-2026-12-12.md` S1 and the S1 instruction names Simon, Andy, and Winnie. Action: keep.
2. S2 · The gap · NOTE · claim: VERIFIED — “actually read”/never shows how, five habits, and the entry question are in `outline-en.md` §1; Gosztyla URL is in `deck-google/README.md`. Minor wording drift: “highlight” for “annotate,” and “block out time” compresses “empty the queue.” Action: keep; align verbs if desired.
3. S2 · The gap · FIX · claim: UNSUPPORTED — “Written before the LLM era … simulate understanding and produce humanlike text” has no listed-file evidence; ABSENT. Action: source it or cut it.
4. S3 · Key insights · FIX · claim: UNSUPPORTED — “Sending an article to an LLM for a summary … is not human-in-the-loop” is not stated in the files; `outline-en.md` §3 supports human-first reading, not this HITL label. Action: define/reword as “summary-first delegates the reading.”
5. S3 · Key insights · FIX · rule/wording — “The human reads one article; the AI learns the route and applies the skill to more articles” is roughly supported by `outline-en.md` §3, but “AI can scale up” implies the agent reads/decides; `slides-outline.md` S3 and `skill/SKILL.md` keep reading human and mapping delegable. Action: say the agent executes the recorded mapping route; the reader checks and decides.
6. S4 · How to teach AI · NOTE · claim: VERIFIED — video-record/narrate on camera, then agent visualizes analyses: `outline-en.md` §3; Jwa citation: `deck-google/README.md`, `demo/claims-check.md`; “one approach” caution: `demo/README.md`. Action: keep.
7. S5 · What a skill means · NOTE · claim: VERIFIED — written routine, contract/steps/outputs/limits, checkable object, refusal list, visible revision: `skill/SKILL.md` and `bullets-3-4-6-7.md` Part 4. Action: keep.
8. S6 · One paper, mapped · NOTE · claim: VERIFIED — Jwa citation, DOI-only, scope, and 9/11/2/0 ratio: `demo/claims-check.md`, `demo/README.md`, `deck-google/README.md`. Action: keep.
9. S7 · Visualization · NOTE · claim: VERIFIED — maps from `demo/` and `combined.svg`: `demo/README.md`; visualization of the human reading: `outline-en.md` §3. Action: keep; thumbnails remain TODO.
10. S8 · The skill · NOTE · claim: VERIFIED — machine-readable skill file/folder: `skill/SKILL.md`; link: `deck-google/README.md`. Action: keep.
11. S8 · The skill · FIX · claim: ABSENT — “clearer presentation for humans” and “AI critical review of the skill” have no artefact; only `deck-google/README.md` TODO. Action: add both or cut the bullets.
12. S9 · Applying the skill · FIX · claim: CONTRADICTED — “Andy’s and Winnie’s runs are in the comparison package”: `comparison/README.md` lists A/B/C only; `skill/SKILL.md` says arm D is pushed and arm E is private/pending deposit. Action: say D is available and E is private/not in the package.
13. S9 · Applying the skill · FIX · claim: UNSUPPORTED — Jiang & Hyland’s citation is verified by `deck-google/README.md`, but “candidate test paper” is ABSENT. Action: cite it as a reference or add a registered test-paper designation.
14. S10 · Results · NOTE · claim: VERIFIED — “pending the runs” matches `deck-google/README.md`; no result values exist in the listed files. Action: remove this slide from the recording cut or fill it after the runs.
15. S10 · Results · NOTE · claim: VERIFIED — Jiang & Hyland (2026), JEAP 80:101647 matches `deck-google/README.md`. Action: keep.
16. S9/S10 · Dong et al. · BLOCKER · claim: UNSUPPORTED — only a pending mention appears in `deck-google/README.md` and the live deck; no title, volume, DOI, or other metadata exists in the listed files. Leave unverified; do not find or guess a DOI. Action: remove from the results slide or mark as an unverified placeholder.
17. S11 · Apply with an agent · FIX · claim: UNSUPPORTED — `skill/SKILL.md` is a skill file, but no listed run shows “other agents can run” it. Action: add an external-agent run log or soften the claim.
18. S11 · Apply with an agent · FIX · claim: ABSENT — no second sample paper appears in the listed files. Action: add the sample or cut the bullet.
19. S11 · Apply with an agent · NOTE · claim: VERIFIED — issue #31 link is in `deck-google/README.md`. Action: keep.
20. S12 · Apply with a chatbot · FIX · claim: ABSENT — no prompt file, chatbot instructions, or second sample paper appears in the listed files. Action: add the artefacts or cut the slide.

**Instructions**
21. S1 · Title · FIX · instruction — Required: add Nobel-style author portraits; source `https://procomm.ieee.org/ai-resources/prompt-and-praxis/entry02/`; Simon at top; Andy and Winnie from Entry 02. Artefact: title slide with three portraits. Missing from README: README says only “author profile pictures,” omitting Nobel style, source URL, Simon-top placement, and Andy/Winnie source. Action: add those details and execute.
22. S4 · How to teach AI · BLOCKER · instruction/rule — Required: prepare a bilingual annotated page with original voice in Chinese and English translation. Artefact: bilingual annotated page. Missing from README: README omits “paper’s text” and the DOI-only/short-quote limit; `demo/README.md` and `skill/SKILL.md` say paywalled material gets short citation-level phrases only, DOI not PDF. Action: rescope to short quotes/paraphrase; do not reproduce Jwa text.
23. S6 · One paper, mapped · FIX · instruction — Required: Simon decides whether the slide stays. Artefact: recorded keep/delete decision and updated deck. Missing from README: the decision, owner, and date; README records the rationale but not the outcome. Action: record the decision.
24. S7 · Visualization · FIX · instruction — Required: embed final map thumbnails. Artefact: slide with final thumbnails and captions. Missing from README: which assets (`intro-map`, `review-map`, `combined`), placement, and captions. Action: specify them before execution.
25. S8 · The skill · FIX · instruction — Required: prepare supporting pages/artefacts. Artefact: human-facing skill presentation plus AI critical review. Missing from README: audience, format, exact files, and location. Action: enumerate the artefacts or cut the TODO.
26. S9 · Applying the skill · FIX · instruction — Required: locate Dong et al. DOI. Artefact: a verified bibliographic record with DOI. Missing from README: full metadata, verification source, and hold rule. Action: leave unverified; do not search or guess a DOI; remove the locate instruction or mark it blocked.

**Rules And Drift**
27. S1 · Title · FIX · drift — live title “Reading Research Articles with Agentic AI” differs from `slides-outline.md` S1 and `deck-minimal.md` “Reading with agentic AI”; live also drops “December 2026.” Action: align or formally approve the retitle.
28. S2 · The gap · NOTE · drift — live uses the part heading, while `slides-outline.md` S2 is “The column says ‘actually read’ but never shows how”; content is preserved. Action: optional alignment.
29. S3 · Key insights · FIX · drift — renamed from “We read ourselves; then the agent learns the route” to “teach AI how to read; AI can scale up,” shifting emphasis from human-first reading to AI scale. Evidence: `slides-outline.md` S3 and `outline-en.md` §3. Action: restore the human-first heading.
30. S4 · How to teach AI · FIX · drift — replaces `slides-outline.md` S4 “The reading routines still work”; the concession is missing. Action: restore the concession or formally reapprove the structure.
31. S5 · What a skill means · FIX · drift — merges outline S8 and S9; refusal cases and “where the skill stops” are not shown, and the series rule from outline S5 is missing. Evidence: `slides-outline.md` S5/S8/S9; `skill/SKILL.md` applicability. Action: restore the list/series rule or link them.
32. S6 · One paper, mapped · FIX · drift — merges outline S10 and S12 and drops outline S11’s step-by-step run. Evidence: `slides-outline.md` S10–S12. Action: restore the run step or state the compression.
33. S7 · Visualization · FIX · drift — new/relocated slide; outline S6/S7’s voice-note-versus-map comparison and plain-text rationale are absent. Evidence: `slides-outline.md` S6/S7. Action: add the rationale or reapprove the cut.
34. S8 · The skill · FIX · drift — no corresponding 16-slide outline slide; it introduces presentation/AI-review content with no artefacts. Evidence: `slides-outline.md`; `deck-google/README.md` TODO. Action: cut until artefacts exist or add it to the approved outline.
35. S9/S10 · Applying/Results · FIX · drift — new application/test-paper results section is not in the 16-slide outline; pending results change the narrative. Evidence: `slides-outline.md`; `deck-google/README.md`. Action: remove it from the recording cut or reapprove the new structure.
36. S11/S12 · Apply the skill · FIX · drift — replaces outline S15/S16’s reader exercise (four relations; your turn) with agent/chatbot application routes. Evidence: `slides-outline.md` S15/S16. Action: restore the reader-exercise ending.
37. Outline S13/S14 · Map value and limits · FIX · drift — missing from the live deck. Evidence: `slides-outline.md` S13/S14; `demo/README.md` limits. Action: restore them or reapprove the 12-slide cut.
38. S7 · Visualization · NOTE · rule — “Combined map” can read as a whole-paper overview; `demo/README.md` says `combined` is an optional join of the two section maps. Action: caption it “Introduction + review only; not a whole-paper overview.”
39. S6/S7 · Jwa · NOTE · rule — no Jwa quality judgment or findings/conclusion paraphrase found; `demo/README.md` says the maps do not judge evidence quality or delivery, and `demo/claims-check.md` maps structure only. Action: keep this compliance.

Counts: 2 BLOCKER · 24 FIX · 13 NOTE. Highest-priority next action: rescope or drop the Slide 4 bilingual paper-text TODO and use only short citation-level quotes/paraphrase, never the Jwa paper text or PDF.
