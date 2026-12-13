#!/usr/bin/env python3
"""Strict review pass over v4 draft via cheaperinference claude-sonnet-55. JSON only, no rewrite."""
import json, urllib.request, pathlib

KEY = open('/home/user/.config/cheaperinference/key').read().strip()
BASE = 'https://api.cheaperinference.com/v1'
ROOT = pathlib.Path('/home/user/Doubao/chats/38456041501149186/pp/entries/entry-03')
draft = (ROOT / 'draft-en.md').read_text(encoding='utf-8')

EVIDENCE = """
## Verified evidence table (do not contradict)

- Worked paper: Jwa (2027), Journal of Second Language Writing 75:101387, DOI 10.1016/j.jslw.2026.101387. Mapped only Introduction ¶1-3 and Literature review ¶4-11; Method is NOT mapped.
- Arm A baseline: 63 nodes; 14/63 nodes locatable from descriptor alone; 10/63 edges anchored on the diagram alone; retains 44 essays, 12 weeks, 116 students; no ladder; gap spread across ¶6, ¶7, ¶10.
- Arm B scholar-seeded (Simon narration + skill): 13 nodes, 17 edges; 13/13 nodes and 9/17 edges verified via companion anchor table; 5 dashed implicit landings; narrowing ladder only inside ¶1-3; whole passage two-pass.
- Arm C second in-house reader (different stance, own narration, same skill): 11 nodes, 15 edges; 11/11 nodes and 10/15 edges verified.
- Arm D Andy outside reader, skill v1.1, no narration: 11 nodes, 14 edges; 10/14 verified, 4/14 inferred, 0/14 unverified.
- Arm E Winnie outside reader: private package; reported 8/14 edges verified; not locally checked. Report only.
- Unregistered probe: a first baseline run was given the four scoring criteria; most gap closed; it was never independently scored.
- Demo paragraph map: 9/11 verified, 2 inferred, 0 unverified.
- Six spoken claims checked against the text: 2 held, 4 held partly, 0 failed outright.
- Candidate test papers: Jiang & Hyland (2026), JEAP 80:101647; Dong et al. (2026), Linguistics and Education, DOI and metadata NOT yet verified.
- Skill file: SKILL.md; refusal list covers humanities essays, book reviews, purely theoretical pieces, annotated bibliographies, non-English texts, papers with no discrete review, theme-organised qualitative reports, mixed-methods papers that state hypotheses, and requests to judge whether a paper is good.

## Live Google Slides deck titles (order must match)
1. Reading Research Articles with Agentic AI
2. The gap: advice protects focus, but does not teach reading
3. Key insights: teach AI how to read; AI can scale up
4. How to teach AI
5. What a skill means in the agentic AI workflow
6. One paper, mapped and checked against the text
7. Visualization of the human reading
8. The skill of reading the paper
9. Applying the skill
10. Results of applying the skill
11. Apply the skill to other papers — readers using an agent
12. Apply the skill to other papers — readers using a chatbot

## Rules
- Flag every number in the draft against the table. A number not in the table or a mismatch must be marked wrong.
- Flag any claim stronger than the evidence: absolute words (proven, perfect, always, never), "expert beats prompt", proven transfer, guaranteed.
- Flag AI cliches, journalese, hedging stacks.
- Flag any fabricated citation, DOI, statistic, or link.
- The blog voice: plain words, short declarative sentences, concession before turn, concrete artefacts, first-person plural, lightly edited colloquial; no journalese.
- Do NOT rewrite the draft. Return machine-readable JSON only.
"""

SYS = ("You are a strict fact-checker and copy editor for an IEEE ProComm practitioner blog. "
       "You do not rewrite prose. Respond with JSON only, no markdown fences.")

body = {
    "model": "claude-sonnet-5.5",
    "messages": [
        {"role": "system", "content": SYS},
        {"role": "user", "content": EVIDENCE + "\n\n## Draft under review\n\n" + draft},
    ],
    "max_tokens": 4000,
    "temperature": 0.0,
}

RESP_SCHEMA = {
    "type": "object",
    "properties": {
        "number_checks": {"type": "array", "items": {
            "type": "object",
            "properties": {
                "draft_text": {"type": "string"},
                "status": {"type": "string", "enum": ["ok", "wrong", "unlisted"]},
                "note": {"type": "string"}
            },
            "required": ["draft_text", "status", "note"]
        }},
        "overclaim": {"type": "array", "items": {"type": "string"}},
        "tone_flags": {"type": "array", "items": {"type": "string"}},
        "deck_check": {
            "type": "object",
            "properties": {
                "order_ok": {"type": "boolean"},
                "mismatches": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["order_ok", "mismatches"]
        },
        "fabrication": {"type": "array", "items": {"type": "string"}},
        "must_fix": {"type": "array", "items": {"type": "string"}},
        "optional": {"type": "array", "items": {"type": "string"}}
    },
    "required": ["number_checks", "overclaim", "tone_flags", "deck_check", "fabrication", "must_fix", "optional"]
}

req = urllib.request.Request(
    BASE + '/chat/completions',
    data=json.dumps(body).encode(),
    headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    method='POST',
)
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
with opener.open(req, timeout=180) as r:
    d = json.load(r)

content = d['choices'][0]['message']['content']
(ROOT / '.v2' / 'review-v4.json').write_text(content, encoding='utf-8')
print("model:", d.get('model'))
print("usage:", d.get('usage'))
print(content[:4000])
