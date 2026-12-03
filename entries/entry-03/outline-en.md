# Entry 03 — outline (writing draft, English)

**Status:** draft for Simon, reworked 3 December 2026 to the meeting decisions. Working copy with live comments lives in [Feishu](https://my.feishu.cn/docx/IdqkdksQpoeDLzxwhsVcNaXenYc); this file is the archived version. Scope settled in [#17](https://github.com/tesolchina/promptpraxis/issues/17) and reworked from [`outline.md`](outline.md) (24 Nov).

Written to be drafted from, not to be built into pages from. For each part this outline records the claim the part has to land, the material it may cite, and the words it gets, plus the traps to avoid in the Chinese notes.

**Position in one line.** Gosztyla's Step 3 is about switching technology off so that you can read. This entry is about leaving it on and having an agent read alongside you. The output is a structure you can see, and the judgement stays yours.

**Scope (D1, settled 3 Dec).** Read the Introduction and the literature review only, up to Method. Not the whole paper. The grammar covered here is one section pair, not six maps across the paper. The whole-paper overview map is deferred to a later entry, and this outline says so plainly rather than implying it is coming inside this one.

## The frame (Simon set this before any reading)

These five points outrank every later paragraph reading. Draft the entry from them before touching the demo paper.

1. **The gap.** Gosztyla's Step 3 stops at advice. The tricky part is that you have to actually read; her remedy is a streamlined routine and time built into the schedule. Advice is not a method. Entry 3 fills that space by demonstration.
2. **The proposition, in order.** An experienced reader reads and narrates on camera. The agent turns the narration into a visualisation. A rough recording is unwatchable; a diagram lands in seconds. The routine then becomes something applicable to other papers, with its applicability limits stated out loud. The reader takes a turn on a paper they are stuck on. What comes after, in one sentence only, is an upload-a-PDF front end; that is the next stage, not this entry.
3. **Explain the word before using it.** Before the word "skill" appears anywhere in the entry, the reader has been told what it means in the AI sense, in plain language with no jargon.
4. **Writing method.** Bullets first, prose second. Do not let the AI write it up. The entry argues by showing. The demonstration is the evidence; anything asserted without a map or transcript behind it is filler.
5. **Consequence for structure.** Routine and demonstration carry the entry. The paper's grammar is the example, not the subject. The close is an instruction to the reader. Anything that explains the paper for its own sake is cut.

One meta-claim, stated once and nowhere else. Long-prose blog posts are a print-era form; this entry carries its argument through diagrams and transcripts.

## The shape of the entry

Seven parts, parallel headings, no 一、二 numbering.

| Part | What the reader has to end up agreeing with | Material | Words |
|---|---|---|---|
| 1 Step 3's gap | Step 3 stops at advice; advice is not a method, and the entry fills the gap by demonstration | Gosztyla 2022; Entry 02 | 未决 |
| 2 What the routine leaves undone | The routines still work, and still produce nothing you can look at | Same source, plus one honest concession | 未决 |
| 3 From narration to map | Reading stays human; the diagram can be delegated | Entry 02's GUI→API move; `entries/entry-03/demo/` | 未决 |
| 4 What a skill is | A routine written down once so a second person can run it identically, with limits stated | `entries/entry-03/skill/` | 未决 |
| 5 Demonstration, the grammar of this paper | The pipeline runs, and a person can check every step against the text | `entries/entry-03/demo/`; Jwa 2027 DOI only | 未决 |
| 6 What the map can and cannot do | A map orients you; it does not read for you | Self-check list, copyright note; the limits stated in the package | 未决 |
| 7 The reader's first exercise | The reader can run the same route on a paper they are stuck on, from what is published | `entries/entry-03/skill/` reader rep; `entries/entry-03/demo/` | 未决 |

> 批注：字数上限（D2）至今未决，表里不填数字；不要沿用上一版的 1,600 词，等 Simon 确认。

## 1 · Step 3's gap

Pick up exactly where Entry 02 stopped. That entry finished the first two of Gosztyla's six steps; this one takes the third, and her own words set the tone, "the tricky part — you have to actually read".

Her five suggestions get one sentence each. Put reading into the schedule (Friday mornings). Fix a sequence (skim, close read, annotate, short summary). Empty the queue or let it go. Cut the distractions (a PDF reader rather than a browser, Wi-Fi off, the phone in another room). Make it pleasant (sofa, good coffee).

Land the point once. All five work by limiting technology, so they answer "how do I stop drifting". They do not answer "what is this paper arguing against". Step 3 here stops at advice; advice is not a method, and the rest of this entry demonstrates a route through that gap.

> 批注：这节只做承接和铺垫，不要复述 Entry 02 的 RSS 与 Zotero 细节；读者没读上篇，一句话交代就够。

## 2 · What the routine leaves undone

Concede before turning. The routines still work, and this entry does not replace them. Then the turn, working is not the same as producing something you can look at.

Two columns, kept as prose rather than a table. Delegable, where the sections start and end, the rhetorical move each one makes, the claims and their qualifiers. Not delegable, whether to trust the paper, whether to use it, what it does to your own argument.

Plant the series rule here and collect it in Part 6. The agent reasons and arranges, the paper supplies the facts, and the person judges.

> 批注：这一段最容易写成"AI 真好用"，克制住，先让步再转折，让步要写得像真的。

## 3 · From narration to map

The human reads first. An experienced reader reads the paper and narrates on camera; the agent's job after that is to turn the narration into a visualisation. The reason to delegate the diagram is plain. A rough recording is unwatchable; a diagram lands in seconds.

Borrow the GUI→API line Entry 02 already taught, but move the object. Not a library to manage, a paper to see. Reading stays human; mapping the text is delegable.

Say why Mermaid. The map is text, so it goes into Git, diffs cleanly, embeds in a page, and a broken edge shows up on a line you can point at. State the price too. Default themes are plain, lines tangle, type runs small, which is exactly the work this entry does.

The narration is input, not an answer key. Where what the reader said differs from what the page says, the difference stays visible on the page; it is not smoothed into agreement.

Material for this part lives in the example layer under `entries/entry-03/demo/`, the narration transcript, the section inventory, and the maps drawn from it.

> 批注：口述稿只是素材，所有结构主张都要能回指到 demo/ 里的逐段清单与图；指不回去的句子不写。

## 4 · What a skill is

Before the word appears, say what this entry means by it. A skill, in the AI sense used here, is a routine written down once so that a second person can run it identically on another paper. It carries the contract, the steps, the outputs, and the limits, so the second person follows the same route rather than improvising a new one each time. Only after that explanation does the entry use the word "skill" itself.

The package has to state where it stops. It fits a conventional empirical article with an IMRaD-ish architecture and a discrete literature review. Outside that shape, a humanities essay, a book review, a purely theoretical piece, an annotated bibliography, a non-English text, or a paper with no review section, the templates are refused rather than forced. The method maps rhetorical structure; it cannot tell the reader whether the paper is any good. On a paywalled paper the map is for personal comprehension.

Material for this part lives under `entries/entry-03/skill/`, the skill file itself and the run records on the second and third papers.

> 批注：这个词第一次出现之前必须先有上面这段无术语解释；先抛 "skill" 再补定义是倒过来的，不允许。

## 5 · Demonstration, the grammar of this paper

The paper is fixed. Jwa, *Journal of Second Language Writing* 75 (2027) 101387, DOI 10.1016/j.jslw.2026.101387. The local PDF stays local; published text cites the DOI and short citation-level phrases only.

The mapped scope is §1 Introduction (p. 1–2, three paragraphs) and §2 Literature review (p. 2–3, eight paragraphs). Method starts §3.1 on p. 3 and is not mapped in this entry. Two maps result. One vertical map for the introduction's narrowing ladder. One landing map for the review, each block pointing at the node it lands on.

The run follows the routine in order.

1. **Set the contract.** Say what will and will not be produced, who judges it, and that every element will be checkable.
2. **Boundaries and inventory.** Locate section starts and ends by reading, not by trusting headings or bookmarks. Number the paragraphs; for each, name the move and pick a 3–8 word anchor quote.
3. **Vertical map.** Draw the introduction's ladder. Nodes are moves, edges are the relation between them, narrows, offsets, documents, pivots, declares.
4. **Landing map.** Draw the review. Each block goes to the node it lands on. If the landing is implicit, use a dashed edge and say so in the table; do not convert an implicit pivot into an explicit one.
5. **Milestone.** Mark the research question as the node everything above points to; verify the edges actually point there.
6. **Verification.** Walk every node and edge back to a page and an anchor. Anything that cannot be anchored is relabelled `unverified`, not deleted and not quietly asserted. State the verified / total ratio.
7. **Limits.** Report what the map cannot represent, in plain sentences.

Every structural claim about the paper carries a page and a short quoted phrase. The divergence between the reader's narration and the page is kept in a separate table, visible rather than repaired. The whole-paper overview map is deferred; this entry does not draw it.

Material for this part lives under `entries/entry-03/demo/`, the Mermaid source, the two maps, the paragraph inventory, the claims table, the divergence table, and the screenshots.

> 批注：第 2 步不要跳过去直接出图，这一步决定后面两张图对不对。配色留到最后半天。Jwa 论文的具体结论仍需回原文核，这里不替它写任何论断。

## 6 · What the map can and cannot do

Three limits, in order of weight. An agent misreads structure and misreads it plausibly, so every map goes back to the text. A map orients; the reading is still yours. On a copyrighted paper, keep to personal comprehension.

State what the map cannot represent. Quality of evidence, citation density, sub-field disputes, how much the study actually delivers. These are left to the reader's own judgement, not filled in by the diagram.

Close with the scope sentence. This entry stops at Step 3. Step 4, a queryable note base, is its own entry.

The value is orientation before the close read. A reader can decide which sections deserve the close read without having done it all, and the decision rests on a checkable map rather than a rough recording.

> 批注：范围声明放结尾，别塞进开头当作免责声明。图能做什么、不能做什么要分开写，不能只列好处。

## 7 · The reader's first exercise

The entry ends as a workshop. The reader takes a turn on a paper they are stuck on, following the same routine in numbered actions. Everything needed to run it has to be reproducible from what is published; Simon, Andy and Winnie will each run the same input through their own agent and peer-review, so no step can rely on a private setup.

The reader rep and the numbered actions live under `entries/entry-03/skill/`; the worked example they compare against lives under `entries/entry-03/demo/`.

One sentence on what comes next. A later stage offers an upload-a-PDF front end, where readers run the analysis on their own papers in the browser. That is next stage, not this entry.

## Decisions before drafting

- **Title and standfirst.** The working title is "Reading with agentic AI: turning a paper into a structure you can see" and needs sign-off.
- **Word ceiling.** 未决 (D2 unresolved). Do not carry over the old 1,600-word figure until Simon confirms.
- **How the maps arrive.** Live `mermaid.js` in the page, or pre-rendered SVG and PNG. Interactive is nicer and breaks more easily; static is stable and needs a rebuild for every edit.
- **One line back in Entry 02.** Its Part 1 still promises "Entry 3 picks up steps three and four", while this entry does step three only.
- **Gate.** Per the 24 Nov rule, the gate lives embed-side only. The current state of `03-embed.html` was not verified when this outline was written; confirm there is no residue before publishing.
- **Deferred, not unresolved.** The whole-paper overview map; Method and the sections after it; the upload-a-PDF front end. None of these is drafted inside this entry.

## Rules while drafting

- No prose colons. This is Traci's rule and survives into every entry.
- Keep people as the subjects. GUIs, APIs and agents do not argue, decide or notice.
- Show the figure or the table before discussing it, never the other way round.
- Keep the seven part headings parallel in structure and close in length.
- Skip the "in conclusion" paragraph. End on the reader's exercise and stop.
- Every claim, number or quotation about the target paper has to be checkable in the text.
- Bullets first, prose second. Outline → bullets → prose, never AI prose first.

> 批注：这版口径按 3 Dec 会议决定与 Simon 在读之前定的框架写；Jwa 论文的具体内容仍需回原文核，这里没有替它写任何结论。
