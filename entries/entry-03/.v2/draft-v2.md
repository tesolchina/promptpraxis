**DRAFT**

# Reading Research Articles with Agentic AI

*A competent prompt can find the parts; the expert supplies the relations and pays for them with anchors.*

### A new form of human-AI partnership

In entry 02, we demonstrated how agentic AI could offer an alternative route to implement the first two steps proposed by Gosztyla in her Nature Career Column. Instead of relying on off-the-shelf software solutions such as Zotero and ______ for research literature management, agentic AI can build mini apps on the fly to meet our customised needs.

When it comes to step 3, the actual reading of the literature, Gosztyla focused on how to manage time effectively and develop an efficient workflow without discussing how to leverage the technology to assist reading. This is understandable as the column was written before the advent of the Large Language Models.

Now Generative AI offers new possibilities given their capabilities to simulate comprehension of natural languages and generate human-like texts. In this entry, we explore how agentic AI can help us read more papers efficiently.

## Gosztyla's advice protects attention, and an agent can also read

Gosztyla's point is plain: you have to actually read the papers. Her five habits are all about attention, how to sit down, focus and keep going. We agree with her, and nothing here replaces the reading. What has changed is that we can now hand part of the arrangement work to an agent.

We are not going to say "here is an article, read it for me." An agent knows a lot about the world and nothing about how we read until we show it. So we show it. We recorded one analysis of one paper in our own field, and gave the agent the PDF, the recording and the script. From that, the agent distils a routine. We do not claim it is best practice. It is a customised practice, ours, and that is the point. The agent has two strengths: it learns from what we show it, and it repeats the same work without tiring. One paper taught once can become ten or a hundred read the same way.

Parts 3 to 6 test that on one worked paper. We use a published article, Jwa (2027), and we describe what it is, not what it found.

## A skill is a written routine, not a smarter model

The word skill needs a stricter meaning here. Much of what experts know is tacit. It travels by apprenticeship, and nobody writes it down. An AI cannot learn from apprenticeship. If it is going to learn anything from us, we have to put it in writing.

So in this entry a skill is a written routine, not a smarter model. Same model, same paper. What differs is that the steps, the output shape and the checks are written down before the reading starts, stated in order, and cannot be revised mid-read. The outputs are section boundaries with pages, a paragraph inventory, one map per section, a claims table, a limits list, and a divergence table when a human narration is the input.

The routine also has a refusal list. It will not take humanities essays, book reviews, purely theoretical pieces, annotated bibliographies or non-English texts. It will not take papers with no discrete review, theme-organised qualitative reports, or mixed-methods papers that state hypotheses. And it will not judge whether a paper is good.

Revisions are visible. Version 1.1 added four rules after two runs on other papers broke it. Version 1.2 adds a rule on the scope of the ladder. This matters for students too. You watch someone else do their work, but your own task will not match theirs. Your teacher will not adapt the demonstration to you. You have to find, at a meta level, which techniques were used and carry them across. A written skill makes that step possible, and it makes it checkable.

## A recording of a reading cannot be checked, but a map can

A recording of someone reading is of little use to a second person. A voice memo of thinking aloud gives no position. You cannot tell whether paragraph 7 is where the speaker is, and you cannot check a sentence you cannot find.

A map lands in seconds because it is spatial. In our worked paper, paragraphs 1 to 3 sit above paragraphs 4 to 11. The review does not continue the introduction's narrowing. It re-derives what paragraph 3 announced. The shape is two passes, not one longer climb, and you see that at a glance.

The turn is not "let the AI read it." The reader still decides whether to trust the paper and whether to use it. What moves is the arrangement: which paragraph does what, and how the review blocks land. What the delegation buys is checkability. Every node carries a short quote and a page, so a second reader can check the map without hearing you. Checking is a lookup, not a re-reading.

One concession, stated once. The arrangement is the cheap half. Whether the argument is any good is untouched, and no map replaces that judgement. Part 6 returns to it.

## Four arms read the same passage, and only anchors made them comparable

We ran the same passage, paragraphs 1 to 3 of section 1 and paragraphs 4 to 11 of section 2, through several arms. We did not map the Method.

Arm A was the baseline: the passage and one instruction, "visualise the structure of this text." It returned 63 nodes. Fourteen could be located from their descriptor alone, and 10 of 63 edges were anchored. It decomposed more finely than the expert arms and kept quoted phrases and numbers such as 44 essays, 12 weeks and 116 students, which the expert move-map loses. But it had no ladder, only paragraph boxes joined by topic continuation, and the gap was spread across paragraphs 6, 7 and 10.

Arm B added our narrated reading and the skill. It returned 13 nodes and 17 edges. All 13 nodes and 9 of the 17 edges were verified against page and quote. Five dashed edges mark implicit landings. A narrowing ladder appears only inside paragraphs 1 to 3, and over the whole passage the shape is two-pass.

Arm C was a second in-house reader with a different stance, her own narration and the same skill. It returned 11 nodes and 15 edges, with 11 of 11 nodes and 10 of 15 edges verified. The structure differed from B's and was still checkable. Arm D, an outside reader with the skill and no narration, returned 11 nodes and 14 edges, 10 of 14 verified and none unverified. A fifth arm, from another outside reader, reported 8 of 14 edges verified, but we could not check that package locally, so we take it as reported and say no more.

We also ran an unregistered probe. When the baseline was given our four scoring criteria, most of the gap closed. We keep that result separate because we never scored it independently.

Our claim is narrower than "expert beats prompt." A competent prompt can find the parts. The expert supplies the relations and pays for them with anchors. The routine also transfers: two operators running it fresh landed at the same grain, which makes it a skill rather than a personal note.

## The map answers one question and can mislead in two ways

The map says which paragraph does what and where the review lands. It does not say whether the study is sound, whether the sample is big enough or whether the finding travels.

Everything it claims is checkable in one move. A node names a quote, the quote is on a page, and you look. If the quote is not there, the node is wrong and the map is wrong. The dashed edges are the honest part. An implicit landing is drawn dashed and marked inferred, and we do not upgrade it to solid because the reading felt right.

Two failures are worth expecting. The first is a tidier argument than the paper made. Edges between documents can rest on topic adjacency alone, which makes the paper look more coherent than it is, so we added an edge gate. The second is the wrong grain. One node per paragraph, per study or per construct are all defensible, but the map means something different in each. The skill fixes a default and logs every merge.

We also checked six claims we made aloud about the paper against its text. Two held, four held partly, and none failed outright. The demo paragraph map came out at 9 of 11 verified, 2 inferred and none unverified.

This is where we pay off the series rule from Part 2. The agent reasons and arranges, the paper supplies the facts, and the person judges. We preregistered two ways to fail. If baseline and seeded runs had converged on the landing, the late gap and the ladder, we would have rewritten this entry to that convergence, not defended it. And an outside map that could not be checked against the passage would have meant the skill only restated one reader's conclusions as a diagram. We would have logged that as a failure. Neither happened. But we do not overclaim. This is one passage, one scorer and one run per arm, and no arm was repeated, by design. One relation also did not travel. The ladder was not the headline of either outside run.

## Your first exercise is to name four relations and check your own narration

You can try this now, on a paper from your own field. Name four relations before you open it: the unstated landing, the gap arriving through evidence, the ladder as succession, and the anchors. A map that has them is checkable. One that does not is decoration.

Start with the introduction only. Three paragraphs are enough to see whether the paper narrows, and enough to stop if it does not.

Then say what each paragraph does, write it down, and find the sentence that licenses each claim. That is how we found the four claims that half-held in our demo, not by reading more carefully. When you share the map, publish the limits with it. A map without its limits list reads as a verdict on the paper.

There are two ways in. Copy our prompt into a chatbot, share one paper and compare what comes back with what you expected. You can repeat this by hand for as many papers as you like, and some of you will want to, to see what the AI is doing. Or point an agent at the skill file and let it run the whole workflow. You still choose which PDFs go in. A later stage will take your own PDF in the browser, but that is the next entry's job.

This post carries its argument through structure and transcript, not through long prose, which we think is a print-era form.

Open one paper. Read three paragraphs of its introduction. Write down what each one does, and find the sentence that says so.

Word count: about 1,500

**HEADINGS**

Gosztyla's advice protects attention, and an agent can also read: reading stays human; arrangement gets delegated
A skill is a written routine, not a smarter model: defines skill as written, fixed, checkable
A recording of a reading cannot be checked, but a map can: spatial maps give lookup-based checkability
Four arms read the same passage, and only anchors made them comparable: results; relations and anchors separate expert from prompt
The map answers one question and can mislead in two ways: scope, limits, failure modes, series rule
Your first exercise is to name four relations and check your own narration: reader task; two paths; closing instruction

**UNANCHORED**

- The sentence "Parts 3 to 6 test that on one worked paper" is structural signposting, not drawn from a specific evidence line.
- "Her five habits are all about attention, how to sit down, focus and keep going" extends the packet's "five habits, all about attention" with illustrative detail not in the packet.
- "Nothing here replaces the reading" is our framing inference from the series rule, not a packet claim.
- "A second in-house reader with a different stance, her own narration" assumes a gender for Arm C's reader that the packet does not state. Change to "its own" or "the reader's" if preferred.
- The sentence "We are not going to say 'here is an article, read it for me'" paraphrases the transcript, not the evidence packet.
- "You can repeat this by hand for as many papers as you like, and some of you will want to, to see what the AI is doing" is drawn from the transcript, not the evidence packet.
- The "edge gate" is stated in the packet as added; the detail that it applies to "edges between documents" is paraphrased from "document/feed edges" and may need checking.