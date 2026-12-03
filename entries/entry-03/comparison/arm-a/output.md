# output.md

## What I treated as "structure"

I treated the passage as a sequence of paragraphs (P1–P11), each already tagged with a page number and word count in the source file. The things I put into the diagram are, in order of how much weight they carry:

1. **Paragraph-level units as nodes.** Each node is one paragraph, not a section heading and not an abstract theme. The node label records: paragraph id, page, the main claim(s) of that paragraph, and the author-year citations that appear in it.
2. **Rhetorical moves / paragraph functions.** Within each node I note what the paragraph is doing: broad context-setting (P1), field-level concerns (P2), stating the present study (P3), review of consensus (P4), evidence on feedback quality and writing improvement (P5), a limitation of that evidence (P6), a second limitation plus theoretical position (P7), further theory and transition to empirical work (P8), empirical cases (P9), a review-level summary with a third limitation (P10), and restating the present study with the research question (P11).
3. **Relations between paragraphs.** Two kinds:
   - **Solid edges** = continuation I read explicitly from the text: the next paragraph opens with a connective phrase that refers back to the previous one ("As such", "Investigating these concerns", "As such, previous literature", "Another point worth noting", "Additional theoretical knowledge", "One such study", "Overall, these studies"), or the paragraphs sit in an explicit before/after order inside Section 1 or Section 2.
   - **Dotted edges** = relations I inferred. They connect review paragraphs or the first statement of the study to the second, explicit statement of the present study (P11). The edge label says what the inference is.

I did **not** treat section titles, citation clusters alone, or any external template (IMRaD funnel, CARS model, etc.) as the structure. Citations are kept inside the node where the source paragraph uses them; I did not cluster references across paragraphs.

## What each node represents

| Node | Page | What it represents |
|---|---|---|
| P1 | p.1 | Broad context: ChatGPT/GenAI in society and education; its criticized limitations and its discourse strengths; benefits for L2 writers. |
| P2 | p.1–p.2 | Narrows to GenAI-assisted L2 writing as a field of inquiry; concerns about overreliance, agency/identity loss, plagiarism; Kubota's warning. |
| P3 | p.2 | Present study, named explicitly: ChatGPT integrated into all writing stages in a South Korean EFL class; action research; contribution to an AI-assisted writing model and AI literacy. |
| P4 | p.2 | Review opening: GenAI changes in L2 writing pedagogy; "not whether but how"; consensus on incorporation; research on actual effects. |
| P5 | p.2 | Versatile roles of GenAI and empirical evidence on feedback quality and revised-essay improvement (Tsai et al.; Song & Song; Strobl et al.). |
| P6 | p.2 | Gap A: evidence shows improvement and uptake but not how students process/engage with feedback; Yan & Zhang's engagement study. |
| P7 | p.2 | Gap B: partial, short-term, research-only implementation; scarce full-integration pedagogical models; theoretical proposals on roles, agency/authenticity, AI literacy and scaffolding. |
| P8 | p.2–p.3 | Further theoretical proposals (Barrot; Su et al.) and transition to empirical classroom studies. |
| P9 | p.3 | Three empirical cases: Tseng & Lin (ADDIE), Yan (one-week practicum), Strobl et al. (two-week synthesis writing). |
| P10 | p.3 | Review summary; Gap C: short-term research-only trials; little work on a comprehensive instructional model; long-term, systematic embedding warranted. |
| P11 | p.3 | Present study, named explicitly again: action research in an authentic EFL classroom; model fostering agency/autonomy; whole-process integration; research question. |

## Relations: what the text states, what I inferred

**Explicitly read from the text (solid edges):**
- P1 → P2: P2 opens "As such", picking up P1's educational-benefit discussion.
- P2 → P3: P3 opens "Investigating these concerns and aiming to advance current discussions", referring back to P2's concerns.
- P4 → P5: P5 expands the "many ways" of examining GenAI intervention named in P4.
- P5 → P6: P6 opens "As such, previous literature has documented the effects of GenAI on writing improvement", summarizing P5.
- P6 → P7: P7 opens "Another point worth noting", a second limitation after P6's.
- P7 → P8: P8 opens "Additional theoretical knowledge came from Barrot (2024)", continuing P7's theory discussion.
- P8 → P9: P9 opens "One such study", taking up P8's list of empirical research.
- P9 → P10: P10 opens "Overall, these studies", summarizing P9's cases.

**Inferred by me (dotted edges), and marked as such on the edge:**
- P3 → P11: P11 restates the same present study with the research question; the restatement link is my inference, though both nodes name the study explicitly.
- P2 → P11: inferred echo between P2's agency/identity concern and P11's aim of fostering agency and autonomy. The text does not say P11 answers P2 directly.
- P6 → P11: inferred link from Gap A (how students engage with feedback) to P11's research question on engagement with the evolving model. P6 does not name the present study.
- P7 → P11: inferred link from Gap B (partial implementation, scarce full models) to P11's whole-process model. P7 does not name the present study.
- P10 → P11: the text says the gap "suggests the need for further empirical investigations", but the present study is named only in P11; the landing on this study is implicit until P11.

## Rendering

- Command: `/opt/vm/preinstall/npm-global/bin/mmdc -i map.mmd -o map.svg`, run in this directory.
- Result: exit code 0; `map.svg` generated (valid flowchart SVG, white background). No render failure.
