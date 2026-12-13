# Reading Research Articles with Agentic AI

*A competent prompt can find the parts; the expert supplies the relations and pays for them with anchors.*

## 1. The gap: advice protects focus, but does not teach reading

In entry 02, we demonstrated how agentic AI could offer an alternative route to implement the first two steps proposed by Gosztyla in her Nature Career Column. Instead of relying on off-the-shelf software solutions such as Zotero and ______ for research literature management, agentic AI can build mini apps on the fly to meet our customised needs.

When it comes to step 3, the actual reading of the literature, Gosztyla focused on how to manage time effectively and develop an efficient workflow without discussing how to leverage the technology to assist reading. This is understandable as the column was written before the advent of the Large Language Models.

Now Generative AI offers new possibilities given their capabilities to simulate comprehension of natural languages and generate human-like texts. In this entry, we explore how agentic AI can help us read more papers efficiently.

Her five habits all defend the time around the reading: put reading in the schedule, fix a sequence, clear the queue, cut the distractions, make it pleasant. None of them opens the reading itself. The gap this entry picks up is what agentic AI can actually do to help us read.

## 2. Key insights: teach AI how to read; AI can scale up

Sending an article to an LLM for a summary or another deliverable delegates the reading; that is not human-in-the-loop. The human reads one article; the design intent is that the AI learns the route so the same routine can be applied to further articles. The two candidate tests here are still pending.

The agent's two strengths are to learn from what we show it and to repeat the same work efficiently. Once the routine is written down, it can be repeated on further papers; the two candidate tests in this entry are still pending.

The series rule, planted here and collected later, is that the agent reasons and arranges, the paper supplies the facts, the person judges.

## 3. How to teach AI

We video-record the process of reading and commenting on a paper — Jwa, *Journal of Second Language Writing* 75 (2027) 101387. The PDF, the recording, and the video script go to the AI, and the agent works out a routine from that record.

Much of what experts know stays tacit. It travels by apprenticeship, and often stays unwritten. An AI has no access to that unsaid record; what it learns from us has to be put in writing, black and white.

This is one customised reading approach the AI can learn and scale; it is not the only way to read. A bilingual annotated page, original voice in Chinese with an English translation, is still pending.

## 4. What a skill means in the agentic AI workflow

In this entry a skill is a written routine, not a smarter model. The variable is not the model; the contract, steps, outputs and checks are. They are written down before the reading starts, stated in order, and held once the reading begins.

The routine produces a checkable object; it returns a refusal instead of guessing when the input is outside its scope; it is revised visibly when evidence breaks it. Version 1.1 added the four rules the second and third runs showed were missing — layout check, grain default, milestone alternatives, edge gate. Version 1.2 scoped the ladder rule, which v1.1 had stated without a span.

The refusal list covers humanities essays, book reviews, purely theoretical pieces, annotated bibliographies, non-English texts, papers with no discrete review, theme-organised qualitative reports, mixed-methods papers that state hypotheses, and any request to judge whether a paper is good. The skill file is `SKILL.md`.

This matters for students too. When you watch a demonstration of someone else's work, your own task rarely matches theirs. The techniques that transfer are the part you carry across; the demonstration itself does not travel.

## 5. One paper, mapped and checked against the text

The demonstration works on one paper, Jwa (2027), mapped over the Introduction (¶1–¶3) and the Literature review (¶4–¶11); the Method is not mapped. DOI: 10.1016/j.jslw.2026.101387.

Arm A, the baseline, got the passage and one instruction, "visualise the structure of this text." It returned 63 nodes of containment. Fourteen could be located from their descriptor alone, and 10 of 63 edges were anchored on the diagram alone. It decomposed more finely than the expert arms and kept quoted phrases and sample numbers, 44 essays, 12 weeks, 116 students, which the expert move-map loses. It had no ladder, and the gap was spread across ¶6, ¶7, and ¶10.

Arm B added our narrated reading and the skill: 13 nodes, 17 edges, all 13 nodes and 9 of 17 edges verified against page and quote. Five dashed edges mark implicit landings. A narrowing ladder appears only inside ¶1–¶3; over the whole passage the shape is two-pass.

Arm C was a second in-house reader with a different stance, its own narration, and the same skill: 11 nodes, 15 edges, 11 of 11 nodes and 10 of 15 edges verified. A different reading, differently structured, still checkable against the page.

Arm D, an outside reader with the skill and no narration, returned 11 nodes and 14 edges: 10 of 14 verified, 4 of 14 inferred, none unverified. A fifth arm, from another outside reader, reported 8 of 14 edges verified, but that package stays private and we could not check it locally; we take it as reported and say no more.

There was also an unregistered probe: when the baseline was given our four scoring criteria, most of the gap closed. We keep it separate because it was never scored independently.

On this one passage, the claim the evidence supports is narrower than "expert beats prompt." A competent prompt can find the parts; the reader supplies the relations and anchors them to a page and a quote. The same passage was then read by two other readers: one in-house with a different stance, one outside with no narration. Both returned checkable maps, though their structures differed. The probe matters here too: it was never independently scored, but given the four criteria the baseline closed most of the gap, so the relations alone are not the whole story.

## 6. Visualization of the human reading

The maps from the worked reading live in the demo folder; the combined map joins the two section maps as an overview.

A recording of a reading is hard to use on its own for a second person. A voice memo of thinking aloud gives no position: you cannot tell whether paragraph 7 is where the speaker is, and you cannot check a sentence you cannot find.

A map is spatial: you can see where each paragraph lands. With ¶1–¶3 above ¶4–¶11, the review does not continue the introduction's narrowing; it re-derives what ¶3 announced. The visible relation is two-pass, not a longer ladder.

Checkability is what the delegation buys: a second reader can check the map without hearing you. An anchored node checks as a lookup; an inferred edge stays dashed and needs reconstruction against the text.

The map withholds the judgement. It does not say whether the study is sound, whether the sample is big enough, or whether the finding travels; it does not weigh evidence quality, citation density, sub-field disputes, tone, persuasion tactics, or how much the study delivers.

Dashed edges mark inferred landings. An implicit landing stays dashed and marked inferred; we do not upgrade it to solid because the reading felt right.

Two failures are worth expecting. The first is a tidier argument than the paper made: edges between documents can rest on topic adjacency alone, which makes the paper look more coherent than it is, so we added an edge gate. The second is the wrong grain: one node per paragraph, per study, or per construct are all defensible, but the map means something different in each; the skill fixes a default and logs every merge.

We checked six claims we made aloud about the paper against its text: two held, four held partly, none failed outright. The demo paragraph map came out at 9 of 11 verified, 2 inferred, none unverified.

## 7. The skill of reading the paper

This section presents the skill to AI and to human users.

The machine-readable skill file is `SKILL.md`. A clearer presentation for humans, and an AI critical review of the skill, are not yet built; those are pending artefacts. The skill folder is `skill/`.

This entry shows the machine-readable routine only. The human-facing write-up and the external AI review are not part of what is demonstrated here.

## 8. Applying the skill

Andy's run, arm D, is in the comparison package. Winnie's run, arm E, stays private, reported only, and not checked locally.

A candidate test paper is Jiang & Hyland (2026), *Journal of English for Academic Purposes* 80:101647. Dong et al. (2026), *Linguistics and Education*, has its DOI and metadata not yet verified; it is listed as a placeholder, not cited until checked.

## 9. Results of applying the skill

Results on the two test papers are pending the runs; no result numbers are reported here.

The two papers are Jiang & Hyland (2026), JEAP 80:101647, and Dong et al. (2026), *Linguistics and Education*, whose DOI and metadata are not yet verified. This section fills after the runs.

## 10. Apply the skill to other papers — readers using an agent

The skill file can be run by other agents. A second paper provided as a sample is still pending.

Readers share their outcome in GitHub issue #31.

Your turn: name four relations before you open the paper — the unstated landing, the gap arriving through evidence, the ladder as succession, and the anchors. Start with the introduction only. Three paragraphs are enough to see whether the paper narrows, and enough to stop if it does not.

## 11. Apply the skill to other papers — readers using a chatbot

The prompt file instructs a chatbot to interact with the reader. A second paper sample is still pending.

Readers share their outcome in issue #31; the chatbot provides the instructions.

There are two ways in. Copy our prompt into a chatbot, share one paper, and compare what comes back with what you expected; repeat this by hand for as many papers as you like, and some of you will want to, to see what the AI is doing. Or point an agent at the skill file and let it run the whole workflow. You still choose which PDFs go in.

A later stage will take your own PDF in the browser; that is the next entry's job.

Open one paper. Read three paragraphs of its introduction. Write down what each one does, and find the sentence that says so.
