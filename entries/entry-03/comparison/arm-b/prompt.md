# prompt.md — arm-b run record

**Inputs used (only these were read):**
- Text: `/home/user/Doubao/chats/38456041501149186/work/src/passage.txt` (Jwa 2027, P1–P11, pp.1–3).
- Seed narration: `/home/user/Doubao/chats/38456041501149186/work/spec/narration.md` (six claims).
- Method: `/home/user/Doubao/chats/38456041501149186/work/repo/entries/entry-03/skill/SKILL.md` (intro-mapper v1.1) and `templates/introduction-moves.md`, `templates/review-blocks.md`, `templates/method-flow.md`.

**Run mode:** expert-reading-first arm. Simon's spoken claims are treated as input seed, not answer key; each claim was traced to a page and anchor sentence, and divergences were kept and labelled rather than smoothed. The skill's 7 steps were followed in order; no step was added. No internet access; `demo/` and `comparison/arm-a/` were not opened.

**Render:** `/opt/vm/preinstall/npm-global/bin/mmdc -i map.mmd -o map.svg`.
