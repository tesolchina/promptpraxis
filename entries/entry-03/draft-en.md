# Reading Research Articles with Agentic AI

*A competent prompt can find the parts; the expert supplies the relations and pays for them with anchors.*

## 1. A new form of human-AI partnership

In entry 02, we demonstrated how agentic AI could offer an alternative route to implement the first two steps proposed by Gosztyla in her Nature Career Column. Instead of relying on off-the-shelf software solutions such as Zotero and ______ for research literature management, agentic AI can build mini apps on the fly to meet our customised needs.

When it comes to step 3, the actual reading of the literature, Gosztyla focused on how to manage time effectively and develop an efficient workflow without discussing how to leverage the technology to assist reading. This is understandable as the column was written before the advent of the Large Language Models.

Now Generative AI offers new possibilities given their capabilities to simulate comprehension of natural languages and generate human-like texts. In this entry, we explore how agentic AI can help us read more papers efficiently.

## 2. The routine works, but it leaves nothing you can hand over

Gosztyla's five habits work, and this entry does not replace them. Assume you already read on a schedule; without that routine the rest would be worthless.

What the routine leaves undone is an output. A finished session ends with a filled slot and a strengthened habit, not with anything you can look at. Working is not the same as producing something checkable.

The delegable part begins here. Where a section starts and ends, the move a paragraph makes, the claim and its qualifier, the evidence the claim rests on, these can be handed over. The rest stays with you: whether to trust the paper, whether to use it, what it does to your own argument. The series rule, planted here and collected in Part 6, is that the agent reasons and arranges, the paper supplies the facts, the person judges.

The agent's two strengths are to learn from what we show it and to repeat the same work efficiently. We record how we read one paper, hand the agent the PDF, the recording and the script, and let it distil a routine; taught once, the same routine can run on ten or a hundred.

## 3. From a recording you cannot check to a map you can

The turn is not "let the AI read it." You still decide whether to trust the paper and whether to use it. What moves is the arrangement, which paragraph does what and how the review blocks land.

A recording of a reading is unusable to a second person. A voice memo of thinking aloud gives no position: you cannot tell whether paragraph 7 is where the speaker is, and you cannot check a sentence you cannot find.

A map lands in seconds because it is spatial. With ¶1–¶3 above ¶4–¶11, the review does not continue the introduction's narrowing; it re-derives what ¶3 announced. The visible relation is two-pass, not a longer ladder.

What the delegation buys is checkability: a second reader can check the map without hearing you, because every node carries a short quote and a page, so checking is a lookup, not a re-reading. One concession, stated once, the arrangement is the cheap half; whether the argument is any good is untouched, and no map replaces it. Part 6 returns to it.

## 4. A skill is a written routine, not a smarter model

Much of what experts know is tacit. It travels by apprenticeship and nobody writes it down. An AI cannot learn from apprenticeship; if it is going to learn anything from us, we have to put it in writing.

In this entry a skill is a written routine, not a smarter model. Same model, same paper. The steps, the output shape and the checks are written down before the reading starts, stated in order, and cannot be revised mid-read. The outputs are section boundaries with pages, a paragraph inventory, one map per section, a claims table, a limits list, and a divergence table when a human narration is the input.

The routine has a refusal list: humanities essays, book reviews, purely theoretical pieces, annotated bibliographies, non-English texts, papers with no discrete review, theme-organised qualitative reports, and mixed-methods papers that state hypotheses are out of scope, and so is any request to judge whether a paper is good.

Revisions are visible. Version 1.1 added four rules after two runs on other papers broke it; version 1.2 adds the rule on the scope of the ladder. This matters for students too: you watch someone else do their work, but your own task will not match theirs, and your teacher will not adapt the demonstration to you. You have to find, at a meta level, which techniques transfer, and carry them across.

## 5. One worked passage, checked run by run

The demonstration works on one paper, Jwa (2027), mapped over the Introduction (¶1–¶3) and the Literature review (¶4–¶11); the Method is not mapped.

Arm A, the baseline, got the passage and one instruction, "visualise the structure of this text." It returned 63 nodes of containment. Fourteen could be located from their descriptor alone, and 10 of 63 edges were anchored. It decomposed more finely than the expert arms and kept quoted phrases and sample numbers, 44 essays, 12 weeks, 116 students, which the expert move-map loses. It had no ladder, only paragraph boxes joined by topic continuation, and the gap was spread across ¶6, ¶7 and ¶10.

Arm B added our narrated reading and the skill: 13 nodes, 17 edges, all 13 nodes and 9 of 17 edges verified against page and quote. Five dashed edges mark implicit landings. A narrowing ladder appears only inside ¶1–¶3; over the whole passage the shape is two-pass.

Arm C was a second in-house reader with a different stance, its own narration and the same skill: 11 nodes, 15 edges, 11 of 11 nodes and 10 of 15 edges verified. Its structure differed from B's and was still checkable. The agency thread returns from the early concern (¶2), the engagement gap (¶6) and the scaffolding need (¶7) to the ¶11 milestone, with intertextuality kept as its own move. Arm C is an in-house second reading, not a named human scholar's.

Arm D, an outside reader with the skill and no narration, returned 11 nodes and 14 edges, 10 of 14 verified and none unverified. A fifth arm, from another outside reader, reported 8 of 14 edges verified, but that package stays private and we could not check it locally; we take it as reported and say no more.

There was also an unregistered probe: when the baseline was given our four scoring criteria, most of the gap closed. We keep it separate because it was never scored independently.

The claim the evidence supports is narrower than "expert beats prompt." A competent prompt can find the parts. The expert supplies the relations and pays for them with anchors. The routine also transfers: two operators running it fresh landed at the same grain, which makes it a skill rather than a personal note.

## 6. The map orients you; it does not read for you

The map answers one question and refuses the rest: which paragraph does what, and where the review lands. It does not say whether the study is sound, whether the sample is big enough, or whether the finding travels.

Everything it claims is checkable in one move. A node names a quote; the quote is on a page; you look. If the quote is not there, the node is wrong and the map is wrong. The dashed edges are the honest part: an implicit landing is drawn dashed and marked inferred, and we do not upgrade it to solid because the reading felt right.

Two failures are worth expecting. The first is a tidier argument than the paper made: edges between documents can rest on topic adjacency alone, which makes the paper look more coherent than it is, so we added an edge gate. The second is the wrong grain: one node per paragraph, per study or per construct are all defensible, but the map means something different in each; the skill fixes a default and logs every merge.

We checked six claims we made aloud about the paper against its text: two held, four held partly, none failed outright. The demo paragraph map came out at 9 of 11 verified, 2 inferred, none unverified.

This is where we collect the series rule from Part 2: the agent reasons and arranges, the paper supplies the facts, and the person judges. We preregistered two ways to fail. If the baseline and seeded runs had converged on the landing, the late gap and the ladder, we would have rewritten this entry to that convergence, not defended it. An outside map that could not be checked against the passage would have shown the skill restating one reader's conclusions as a diagram; that would have been logged as a failure. Neither happened. But we do not overclaim: one passage, one scorer, one run per arm, no arm repeated, by design. One relation also did not travel; the ladder was not the headline of either outside run.

## 7. Your first exercise: name four relations, check your own narration

You can try this now, on a paper from your own field. Name four relations before you open it: the unstated landing, the gap arriving through evidence, the ladder as succession, and the anchors. A map that has them is checkable. One that does not is decoration.

Start with the introduction only. Three paragraphs are enough to see whether the paper narrows, and enough to stop if it does not. Then say what each paragraph does, write it down, and find the sentence that licenses each claim. That is how we found the four claims that half-held in our demo, not by reading more carefully. When you share the map, publish the limits with it; a map without its limits list reads as a verdict on the paper.

There are two ways in. Copy our prompt into a chatbot, share one paper and compare what comes back with what you expected; repeat this by hand for as many papers as you like, and some of you will want to, to see what the AI is doing. Or point an agent at the skill file and let it run the whole workflow. You still choose which PDFs go in. A later stage will take your own PDF in the browser; that is the next entry's job.

This post carries its argument through structure and transcript, not through long prose, which we think is a print-era form.

Open one paper. Read three paragraphs of its introduction. Write down what each one does, and find the sentence that says so.
