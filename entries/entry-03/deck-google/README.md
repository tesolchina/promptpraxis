# Entry 03 — Google Slides working deck

Working deck for the recording route, built alongside [`../deck-minimal.md`](../deck-minimal.md) and [`../slides-outline.md`](../slides-outline.md).

- Deck: https://docs.google.com/presentation/d/1vIccBKRWUEFgg1lkm6dmHSAsUMI06Xbzj7x2fujaAvU/edit
- Backup before the 12 Dec 2026 polish: https://docs.google.com/presentation/d/1uo3mmPlwZRPbqic1yHReFRcOWZ_67RZssSQJRapQfTg/edit

## Build

`build_requests.py` generates the Slides API `batchUpdate` requests in `requests.json`
(12 slides, clean 16:9 grid; Arial; house accent `#00629b`; TODO lines in grey italic).
The deck is edited in place through the Composio `googleslides` connection; `requests.json`
records the applied layout and wording for rollback.

## Verified references on the slides

- Gosztyla, Nature Careers, 2022 — https://www.nature.com/articles/d41586-022-01878-7
- Jwa, JSLW 75 (2027) 101387 — https://doi.org/10.1016/j.jslw.2026.101387 (DOI only, no PDF)
- Jiang & Hyland (2026), JEAP 80:101647 — https://doi.org/10.1016/j.jeap.2026.101647
- Skill file: [`../skill/SKILL.md`](../skill/SKILL.md)
- Demo maps: [`../demo/`](../demo/)
- Discussion: issue #31 — https://github.com/tesolchina/promptpraxis/issues/31

## Still pending (marked TODO on the slide, not yet executed)

- Slide 1: author profile pictures.
- Slide 4: bilingual annotation page (original voice Chinese, English translation).
- Slide 7: embed the final map thumbnails.
- Slide 8: supporting pages/artefacts for presenting the skill to AI and human readers.
- Slide 9: Dong et al. (2026), *Linguistics and Education* — DOI/link not yet located; do not cite until verified.
- Slide 10: results on the two test papers, pending the runs.
- Slide 6: keep or delete — the paper is introduced earlier; Simon's call.

## Note on speaker notes

The available connector does not expose speaker-note writing, so pending items are kept
as grey italic TODO lines on the slide itself rather than in the notes pane.
