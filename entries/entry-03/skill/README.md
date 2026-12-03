# intro-mapper — a reusable reading skill

## What "skill" means here, in plain words

When people talk about a "skill" for an AI assistant, they do not mean a fact the model already knows, and not a one-off prompt typed in each time. It is a short written set of standing instructions you hand over once: a folder that says, "when this task comes up, here is the routine, the rules, and what to refuse." The assistant keeps its general intelligence; the skill supplies the specific procedure. The difference from a prompt template matters. A template gives a fill-in-the-blank sentence shape, and the assistant improvises the judgment each time. A skill also fixes the order of actions, the check that must pass before the next step, the allowed labels, and when the task should be declined rather than forced. A prompt template is a blank form; a skill is a small runbook with guardrails. It is reusable: the same folder works on paper after paper, as long as the paper fits its shape.

## Where it lives and how it is triggered

The skill lives in this folder:

```
entries/entry-03/skill/
├── SKILL.md          # routine, rules, limits, templates
├── README.md         # this file
├── first-rep.md      # 20–30 minute practice exercise
└── templates/
    ├── introduction-moves.md
    ├── review-blocks.md
    └── method-flow.md
```

Any agent that reads `SKILL.md` files (Claude, Cursor, Codex-style agents, similar tools) can load it. Two ways:

- **Automatic:** place the folder under your agent's skills directory; the assistant picks it up when a matching task appears. The `description` line in `SKILL.md` is what matching looks at.
- **Manual:** ask the assistant to read `SKILL.md` first. A copyable invocation:

```
Read entries/entry-03/skill/SKILL.md and follow its routine on the paper at <path>. Map Introduction and literature review only, up to Method.
```

## What it does

- Takes one conventional empirical paper and maps the rhetorical structure of its Introduction and literature review.
- Produces a paragraph inventory: one line per paragraph, naming the move and carrying a 3–8 word anchor quote from the page.
- Draws a per-section map: the introduction's narrowing ladder, and review blocks landing on the present study or on a gap.
- Verifies every node and edge against a page and quote, labelling each `verified`, `inferred`, or `unverified`, and reports the verified-to-total ratio.
- States what the map cannot show, in plain sentences, and hands you a short exercise for your own paper.

## What it does not do

- It does not summarize the paper, explain its findings, or retell the argument.
- It does not judge whether the paper is good, novel, well-sourced, or worth citing.
- It does not read for you silently: every structural claim traces to a quoted phrase on a recorded page.
- It does not repair weak evidence. Items that cannot be anchored stay in the table as `unverified`; they are not deleted or asserted quietly.
- It does not redistribute a paywalled file. On a paywalled paper the map is for personal comprehension; only the DOI appears publicly.

## When not to use it

- **Humanities essays, monograph chapters, book reviews, commentaries, editorials, letters** — built around an argument, not moves toward a research question.
- **Purely theoretical or conceptual pieces** with no empirical study to land on.
- **Annotated bibliographies or survey articles** whose object is the literature itself.
- **Non-English texts.** The move labels and anchor checks are built on English academic prose.
- **Papers with no review section** and no equivalent block.
- **Requests to assess quality, contribution, or novelty.** That is a different job.
- **Anything outside Introduction and review** unless the Method flow template is explicitly requested.

If a paper falls in one of these groups, the correct outcome is to say the template does not fit and stop, not to bend the steps until the paper matches them.
