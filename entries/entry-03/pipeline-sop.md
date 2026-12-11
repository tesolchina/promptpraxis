# Blogging from a lesson — the pipeline, one page

Written 9 Dec 2026 from the 8 Dec conversation. It records the workflow as Simon
described it, the parts that already exist in code, and the two decisions that
are still open. It is a SOP, not a plan for a specific entry.

## Why this pipeline rather than writing first

The blog runs on the same route as ordinary teaching preparation: idea → slides →
talk → text. Nothing new is invented for it, which is the only reason it can run
every week. The by-product is a flipping-the-classroom asset, because the talk
that becomes the entry is also the video students watch before class.

## The five stages

| # | Stage | Tool | Output kept |
|---|---|---|---|
| 1 | Outline | Simon, five bullets, one idea per slide | `outline.md` |
| 2 | Deck | agent turns bullets into HTML slides, 16:9, one idea per page, page number = segment number, type large enough for screen recording | `deck.html` |
| 3 | Talk | browser recorder at `recorder.aitutor.ink` (`tesolchina/lessonRecorder`), one page per take so the transcript aligns to the page without slicing | `transcript.txt`, `captions.vtt`, `meta.json` |
| 4 | Video | optional: MiniMax TTS re-reads the transcript for a clean voice track; recording is edited per segment | `seg-01.mp4` … |
| 5 | Entry | agent maps each segment's claims to anchors, drafts the seven-part skeleton, Simon rewrites in his own words | `entry.md` |

Each published segment shows the video above and the formal paragraph below. The
page is the unit: page number, segment number and paragraph number are the same
number, which is why one-take-per-page matters.

## The three rules that carry the entry

1. **The transcript is an artifact, not scrap.** It is the "narration" arm in any
   "what I said vs what I wrote" comparison. If it is discarded, that comparison
   cannot be made later.
2. **Anchor pass before prose.** Every claim spoken in the talk has to come back
   to a page and a quotation. The entry's one-claim-one-anchor rule breaks on the
   first unanchored sentence, and spoken sentences are full of them.
3. **Publish the gap between the two versions.** Where the talk is vague is
   exactly where the writing has to supply the missing step. Showing that pair is
   stronger evidence than any claim about the method's usefulness, and it costs
   nothing because both artifacts already exist.

## What already exists, and what does not

`lessonRecorder` already does stage 3 and most of stage 4: screen plus microphone,
pause and resume, chunked IndexedDB writes, live captions, post-hoc `retranscribe`
through real ASR, mp4/webm output with duration repair, and a share page with
`transcript.txt` / `meta` / `captions.vtt` that an agent can read without a human
copy-pasting.

The gap is stage 5. The existing AI summary answers "what was this about"; it does
not produce a submittable entry, and it has no "said vs written" view. The
addition is small: a `post` step that takes transcript plus summary and returns
the seven-part skeleton and a list of claims still missing anchors, leaving the
transcript untouched beside it for diffing.

## Two decisions that are still open

**Original voice vs synthetic voice.** Keep both rather than replace. The original
recording is the evidence for the "spoken" arm; TTS is only the playback copy.
Replacing it entirely turns the comparison into "model read it vs Simon wrote it",
which is half as convincing. Cheapest arrangement that preserves the evidence:
TTS on the segment pages, original audio and transcript in an appendix, one line
saying so.

**What counts as one entry's worth of talk.** Counting by a ten-minute narration
is more honest than counting words: ten minutes of English speech is roughly
1,300–1,500 words, which is also the length limit already set for this entry. It
also makes the cost obvious — one more slide deck and one transcript per entry,
near zero if the lesson was being prepared anyway, not worth doing if the deck
exists only for the blog.

## Cost, stated plainly

Per entry: five slides, one recording session, one anchor pass. If the lesson is
being prepared regardless, the marginal cost is the anchor pass and the rewrite.
If not, the pipeline is not cheaper than writing, and should not be used to justify
a deck that has no other purpose.
