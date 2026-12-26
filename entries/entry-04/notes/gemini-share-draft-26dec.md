# Gemini share — latest draft state (26 Dec 2026)

Source: https://share.gemini.google/6y1JiqtPRp4Y
(redirects to `gemini.google.com/share/418e097640378ef32d54359497f6c234`; read through the built-in browser — anonymous curl hits the login wall). Published 26 Dec 2026 21:53 HKT.

## Agreed writing state, mirrored into the Feishu draft

Feishu doc: https://my.feishu.cn/docx/NC4Ud7RvRoUEwJxh80hcxsWlnIf (rev 826 after this pass).

- **Title (confirmed):** How can an AI agent conduct research autonomously?
- **Standfirst:** see the "New Standfirst" paragraph in the Feishu doc; no Chinese in the entry body.
- **Part 1 · An autonomous pipeline for doing research on AI:** plain-language three-module paragraph (ideation / experimentation / write-up and review) + simplified three findings (AI reviewing roughly matches human agreement; stronger models + more compute give higher-rated papers; one of three workshop papers passed, negative result later withdrawn by protocol; bugs/hallucinations/citation errors/main-conference gap remain). Flowchart figure is a placeholder to be redrawn ourselves.
- **Part 2 · Module 1 — Ideation:** latest prose now in Feishu:
  - Upstream: four stages — input/seeding (v1 starter setup vs v2 research brief), idea proposal and archiving, novelty filtering and verification, candidate selection; caveat that novelty screening is not scientific validation.
  - Our own run: starting topic; idea generation and reflection (deepseek-v3.2, three ideas, one reflection pass); literature check (Semantic Scholar 403 → OpenAlex-only, all `partial`); AI debate and selection → `adaptive_state_aware_hinting`.
  - Boundaries: external API fragility; advisory selection, not ground truth; unvalidated assumptions (no experiments yet).

## Gateway Gemini call (verified this round)

The cheaper-inference gateway exposes Gemini models over its OpenAI-compatible endpoint (`https://api.cheaperinference.com/v1/chat/completions`). Verified:
- `gemini-2.5-flash` — chat completion returns OK.
- `gemini-3.5-flash-lite` — HTTP 200 but empty body; prefer `gemini-2.5-flash` for drafting follow-ups.

Key stays in `~/.config/cheaperinf/key`; nothing credentialed is written to the repo. The gateway is OpenAI-compatible only; Gemini CLI / native `generateContent` protocol is not routed through it (per earlier gateway-protocol check).

## References

- **Verified:** Alam, N., Maniktala, M., Mostafavi, B., Chi, M., & Barnes, T. (2023). Does knowing when help is needed improve subgoal hint performance in an intelligent data-driven logic tutor? *AAAI-23 Proceedings*, 15895–15902. https://ojs.aaai.org/index.php/AAAI/article/download/26887/26659 (assistance dilemma / adaptive subgoal hinting; directly supports the "adaptive hint timing" topic).
- **To confirm before publication:** the ITS meta-analysis Gemini suggested (Ma, Adesope, Nesbit & Liu, 2014, *Journal of Educational Psychology*, "Intelligent Tutoring Systems and Learning Outcomes: A Meta-Analysis") — check exact volume/issue/pages/DOI before it goes into the entry.

## Cleanup items still in the Feishu doc

- The Part 1 recap/scope/audience/Visual V1 bullets currently sit under Part 2; move them back to Part 1 on the next edit.
- Stray empty paragraphs remain as spacing; old internal ideation bullets are labeled "Internal source notes (retained for drafting; not part of the entry body)".
- Part 3 (Module 2 — Experiments) prose has not been drafted yet. The chat only opened the Socratic discussion: issue 1 asked why the experimentation stage is a branching tree search with error-handling nodes rather than a linear script.
