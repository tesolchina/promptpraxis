# Skill concept pack — Part 2 scaffolding (prep notes, not blog prose)

Purpose: support the Part 2 description of what a skill is in this setup, and how it is
extracted from a record of human reading. Everything below is drawn from the deposited
`skill/SKILL.md`, `draft-en.md`, the 13 Dec transcript, and `comparison/results.md`.
No external citation is invented here; citable external anchors are a separate check.

## 1. What this is NOT (wording guardrails)

- Not training the agent. No weights are updated, no fine-tuning happens, nothing is
  "memorized" into the model between papers.
- Not a smarter model. The variable is the written routine, not the model behind it.
- Not a summary or a verdict. The output maps argument structure; it does not say
  whether the paper is good, novel, or well-sourced.

## 2. What the skill IS (deposited vocabulary)

A skill here is a written routine the agent reads and follows each run. The model itself
stays unchanged; the routine can be handed to another agent (WorkBuddy, Doubao Agent,
Codex, Claude Code, Antigravity) and that agent runs the same steps.

The routine has five fixed parts, stated before the paper opens:

1. **Contract** — inputs (one paper; sections in scope) and outputs (boundaries,
   inventory, maps, claims table, divergence table, limits, first rep).
2. **Steps** — ordered actions from boundaries to limits.
3. **Criteria** — observable, checkable criteria for each step; two readers should name
   the same start/end paragraph and the same node count.
4. **Refusal list** — input types the routine will not squeeze into the template
   (humanities essays, book reviews, theoretical pieces, non-English text, no discrete
   review section, quality judgements, paywalled file sharing).
5. **Failure modes** — how failures are recorded and labelled, not silently repaired;
   unverified items stay in the output with a one-sentence note.

The core property is checkability: every node and edge traces to a page and a short
anchor quote, labelled `verified` / `inferred` / `unverified`. A dashed edge stays
dashed.

## 3. Extraction from a human behavior record — what actually happened

Sequence as deposited:

1. **Record.** One human researcher reads the Jwa paper aloud while screen-recording;
   artifacts are the PDF, the recording, and the video script/transcript.
2. **Write down the reading.** From the record, name what each paragraph does (move),
   which relation connects blocks, how anchors are chosen, and how boundaries are set.
3. **First written version (v1).** The routine is written out from the demonstration.
4. **Revise from failures, not from the video.** Two other runs surfaced failures
   (layout/columns, grain, milestone alternatives, pseudo-certainty edges); each failure
   was kept and written back into a rule. v1.1 = four rules added after the second and
   third runs.
5. **Scope revision from outside operators.** Two operators ran v1.1 without narration
   and both read the passage as two-pass; v1.2 scoped the ladder rule rather than
   leaving it as a blanket ban.

Point worth making in the entry: extraction is not the agent "watching and learning"
the video. It is turning tacit moves into written, checkable, re-runnable clauses. Later
revisions are failure-driven: the record of what broke, written back into the file. The
agent does not get progressively smarter between runs.

## 4. Tacit-knowledge framing (transcript language)

- Much expert know-how stays unwritten and travels by apprenticeship. An agent has no
  access to the unsaid record; what it can use has to be put in writing, black and
  white.
- What transfers at the meta level is the technique; the demonstration itself does not
  travel to another paper or another task.

## 5. Open items before this description goes near the body

- Confirm the actual recording/transcript assets that will be referenced (repo holds
  the transcript md only; no video file deposited yet).
- Decide whether the blog names the five routine parts above, or only refers to the
  skill file for detail.
- External conceptual anchors (procedural / tacit knowledge, agent skill as a loadable
  instruction package): needs a literature/background check; no source cited here yet.
- Keep the co-author and Arm E red lines out of any Part 2 claim: Jiang/Dong are not
  independent third-party validation; Arm E is reported only.

## Source pointers

- `skill/SKILL.md` v1.2 — contract, steps, criteria, refusal list, failure log.
- `draft-en.md` §3–§4 — how the teaching works; what a skill means in the workflow.
- `transcript-walkthrough-13dec.md` — tacit knowledge and transfer framing.
- `comparison/results.md` — the narrow claim the evidence supports.
