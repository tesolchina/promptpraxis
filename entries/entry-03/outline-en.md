# Entry 03 — outline (writing draft, English)

**Status:** draft for Simon, 3 December 2026. Working copy with live comments lives in [Feishu](https://my.feishu.cn/docx/IdqkdksQpoeDLzxwhsVcNaXenYc); this file is the archived version. Scope settled in [#17](https://github.com/tesolchina/promptpraxis/issues/17) and reworked from [`outline.md`](outline.md) (24 Nov).

Written to be drafted from, not to be built into pages from: the claim each part has to land, the words it gets, the material it may cite, the maps it has to show, and the traps to avoid.

**Position in one line.** Gosztyla's Step 3 is about switching technology off so that you can read. This entry is about leaving it on and having an agent read alongside you — the output is a structure you can see, and the judgement stays yours.

**Scope.** Step 3 (read) only. Step 4 (organize) belongs to a later entry, and the text has to say so plainly rather than imply it.

## The shape of the entry

Five parts, parallel headings, no 一、二 numbering. Ceiling of 1,600 English words, which is Traci's cap for the series.

| Part | What the reader has to end up agreeing with | Material | Words |
|---|---|---|---|
| 1 The hard part | The difficulty in Step 3 is reading, not finding; all five routines defend attention by limiting technology | Gosztyla 2022; Entry 02 | ~220 |
| 2 What the routine leaves undone | The routines still work, and still produce nothing you can look at | Same source, plus one honest concession | ~260 |
| 3 From page to structure | Reading stays human; mapping can be delegated; Mermaid does the job and looks plain by default | Entry 02's GUI→API move; section templates | ~400 |
| 4 Six maps from one paper | The pipeline runs, and a person can check every step of it | Chosen paper, prompts, Mermaid source, screenshots | ~450 |
| 5 Limits and value | A map orients you; it does not read for you | Self-check list, copyright note | ~250 |

## 1 · The hard part

Pick up exactly where Entry 02 stopped. That entry finished the first two of Gosztyla's four steps; this one takes the third, and her own words set the tone: "the tricky part — you have to actually read".

Her five routines get one sentence each: put reading into the schedule (Friday mornings); fix a sequence (skim, close read, annotate, short summary); empty the queue or let it go; cut the distractions (a PDF reader rather than a browser, Wi-Fi off, the phone in another room); make it pleasant (sofa, good coffee).

Land the point once: all five work by limiting technology, so they answer "how do I stop drifting". They do not answer "what is this paper arguing against".

> 批注：这节只做承接和铺垫，不要复述 Entry 02 的 RSS 与 Zotero 细节；读者没读上篇，一句话交代就够。

## 2 · What the routine leaves undone

Concede before turning. The routines still work, and this entry does not replace them. Then the turn: working is not the same as producing something you can look at.

Two columns, kept as prose rather than a table. Delegable: where the sections start and end, the rhetorical move each one makes, the claims and their qualifiers. Not delegable: whether to trust the paper, whether to use it, what it does to your own argument.

Plant the series rule here and collect it in Part 5: the agent reasons and arranges, the paper supplies the facts, and the person judges.

> 批注：这一段最容易写成"AI 真好用"，克制住，先让步再转折，让步要写得像真的。

## 3 · From page to structure

Borrow the GUI→API line Entry 02 already taught, but move the object: not a library to manage, a paper to see.

Say why Mermaid: the map is text, so it goes into Git, diffs cleanly, embeds in a page, and a broken edge shows up on a line you can point at. State the price too: default themes are plain, lines tangle, type runs small — which is exactly the work this entry does.

The table below decides how many maps Part 4 has to produce, and it appears before the demo so that readers hold the templates while they look at the results.

| Section of the paper | What it should become |
|---|---|
| Introduction | CARS moves: establish the territory, indicate the gap, occupy the niche |
| Literature review | Thematic clusters: the lines the literature is organised along |
| Method | A flow: participants, materials, steps, analysis |
| Theoretical framework | Connected boxes: which concept carries which |
| Findings and Discussion | Argument structure: claim, evidence, qualifier |
| Whole paper | Relations between sections, not a table of contents |

One line of method: the templates follow the rhetorical work a section does, not a colour scheme someone liked.

## 4 · Six maps from one paper

The paper is fixed: Jwa, *Journal of Second Language Writing* 75 (2027) 101387. Every specific statement about it in the finished entry has to come from the text itself; this outline keeps only the actions, never the findings.

1. **Set the contract.** Use the series planning contract: what will be produced, what will not, and who judges.
2. **Hand the paper over.** Ask for sections first and the move each one makes, in text only, no graphs. A wrong structure drawn is a wrong structure amplified.
3. **Draw the section maps.** One map per row of the template table.
4. **Draw the overview.** The test is whether a reader can say from the map alone what the paper argues against, with what, and how far it is willing to go.
5. **Do the visual pass.** `themeVariables`, `classDef`, type and layout. The target is legible hierarchy, not "prettier than default".
6. **Put it back.** Mermaid source into the repo, maps into the page, `Reading_Status` into `found.csv`.

One check per step: confirm section boundaries against the text; look for a rhetorical move that was forced onto a section; ask which counter-argument the overview dropped; look for an edge nobody can explain.

> 批注：第 2 步不要跳过去直接出图，这一步决定后面五张图对不对。第 5 步留到最后半天，配色最耗时间。

## 5 · Limits and value

Three limits, in order of weight. An agent misreads structure and misreads it plausibly, so every map goes back to the text. A map orients; the reading is still yours. On a copyrighted paper, keep to personal comprehension.

Close with the scope sentence: this entry stops at Step 3, and Step 4, a queryable note base, is its own entry.

Give the value as one number: forty pages, ten minutes on structure, then a decision about which sections deserve the close read.

> 批注：范围声明放结尾，别塞进开头当作免责声明。

## Five decisions before drafting

- **Title and standfirst.** The working title is "Reading with agentic AI: turning a paper into a structure you can see" and needs sign-off.
- **How the maps arrive.** Live `mermaid.js` in the page, or pre-rendered SVG and PNG. Interactive is nicer and breaks more easily; static is stable and needs a rebuild for every edit.
- **One line back in Entry 02.** Its Part 1 still promises "Entry 3 picks up steps three and four", while this entry does step three only.
- **Deadline.** The page carries 30 November. If drafting starts now, there are two clear days, as laid out below.
- **Gate.** No front-end password gate, per the decision of 29 November. The current state of `03-embed.html` was not verified when this outline was written, so confirm there is no residue before publishing.

## Two days

| Block | Work |
|---|---|
| Day 1, morning | Parts 1 and 2, about 480 words. The material exists; settle the voice first. |
| Day 1, afternoon | Part 3 and the template table. Run the chosen paper once to see whether every section fits a template. |
| Day 2, morning | Part 4. Maps good enough to read; colour comes later. |
| Day 2, afternoon | Part 5, the Entry 02 line, then cut the whole text to 1,600 words. |

## Rules while drafting

- No prose colons. This is Traci's rule and it survives into every entry.
- Keep people as the subjects. GUIs, APIs and agents do not argue, decide or notice.
- Show the figure or the table before discussing it, never the other way round.
- Keep the five part headings parallel in structure and close in length.
- Skip the "in conclusion" paragraph. End on limits and value and stop.
- Every claim, number or quotation about the target paper has to be checkable in the text.

> 批注：这版只改语言与行文结构，事实口径没动；Jwa 论文的具体内容仍需回原文核，这里没有替它写任何结论。
