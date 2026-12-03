# output.md

## What the graph is

The graph maps the structure of Jwa (2027), *Journal of Second Language Writing* 75, 101387, Sections 1 (Introduction, P1–P3) and 2 (Literature review, P4–P11), p.1–p.3. It has **63 nodes** and **63 edges**.

## Node layers

- **Root node** — the passage as a whole: title, source, section range, and page span (p.1–p.3).
- **Section nodes (2)** — `S1` Introduction (P1–P3, p.1–p.2) and `S2` Literature review (P4–P11, p.2–p.3). These boundaries are stated in the file header.
- **Paragraph nodes (11, P1–P11)** — one per numbered paragraph, each tagged with its marker and page(s), e.g. `[P7] p.2`. The tag states what the paragraph is about in one line.
- **Content nodes (49, e.g. `P1a`, `P7d`)** — the arguments, claims, cited studies, findings, concepts, gaps, and the research question that appear inside that paragraph. Citations are kept attached to the claim they support.

### Node-by-node content

- **P1 (p.1), mixed reception of GenAI in education:** `P1a` ChatGPT (GPT-3.5) release and spread across sectors; `P1b` criticisms (opaque processing, misinformation, restricted context, apathetic interactions; Garg et al., 2023); `P1c` countervailing strength (control over sophisticated discourse skills; Benzon, 2023); `P1d` listed abilities (translation, revision, editing, paraphrasing, content searching, text generation); `P1e` benefits (easing cognitive burden for L2 writers; Guo et al., 2022, Zhang et al., 2023; facilitating L2 acquisition; Song & Song, 2023, Strobl et al., 2024).
- **P2 (p.1–p.2), hopes and concerns in the dialogue:** `P2a` GenAI-assisted L2 writing as a prominent inquiry area; `P2b` hopes/concerns as central in JSLW vol. 62 (2023); `P2c` scholars' hesitation to integrate despite acknowledged potential; `P2d` agency/identity erosion and plagiarism risk (Cardon et al., 2023; Pecorari, 2023); `P2e` Kubota (2023) partner vs competitor/dictator metaphor.
- **P3 (p.2), present study stated in the introduction:** `P3a` full ChatGPT integration across planning/drafting/revising in a South Korean university EFL class; `P3b` action research and an evolving model; `P3c` stated contribution (sound AI-assisted writing classroom model; effects on AI literacy).
- **P4 (p.2), consensus shift:** `P4a` groundbreaking changes to L2 writing pedagogy; `P4b` immediate/individualized/detailed feedback driving intervention research; `P4c` Pecorari (2023) not-whether-but-how; `P4d` consensus that benefits outweigh existential concerns.
- **P5 (p.2), documented effects and studies:** `P5a` four versatile roles with citations; `P5b` GenAI feedback outperforming corpus-based systems (cf. Yan & Zhang, 2024); `P5c` Tsai et al. (2024) revised-essay score comparison; `P5d` Song & Song (2023) 12-week platform vs teacher-led class; `P5e` Strobl et al. (2024) noticing and value-added revisions, content focus.
- **P6 (p.2), limit of the evidence:** `P6a` revisions signal high feedback quality and uptake; `P6b` evidence does not reveal processing/engagement, so claims stay provisional; `P6c` Yan & Zhang (2024) behavioral/cognitive/affective engagement varying by proficiency.
- **P7 (p.2), integration gap and theory:** `P7a` partial, short-term, research-only implementation; `P7b` scarcity of full-integration pedagogical models; `P7c` Wang (2024) three functions; `P7d` Sandstead & Kibler (2025) on Ouyang & Jiao (2021): supported/empowered vs directed, voice; `P7e` intertextual/multivoiced AI text lacking authentic voice (Kristeva, 1986; Wertsch, 1998); `P7f` preserving agency by appropriating AI feedback (Tardy, 2006); `P7g` alignment with AI literacy scholarship; `P7h` prompting/engagement challenges and need for systematic scaffolding.
- **P8 (p.2–p.3), further theory and emerging empirical work:** `P8a` Barrot (2024) stage-by-stage uses; `P8b` Su et al. (2023) argumentative-classroom methods and rubrics/frameworks for ChatGPT's reactive nature; `P8c` growing empirical integration research.
- **P9 (p.3), three empirical studies:** `P9a` Tseng & Lin (2024), ADDIE model (Aldoobie, 2015), Taiwanese EFL class, voice/autonomy preserved; `P9b` Yan (2023), 116 students, one-week practicum, five tasks, tip exchange and peer review; `P9c` Strobl et al. (2024), two-week two-source synthesis, comparing drafts, reflecting/noticing/revising.
- **P10 (p.3), synthesis and gap:** `P10a` implementation routes and integrity balance; `P10b` short-term research-only trials; `P10c` existing work split into role-theorizing and improvement-analysis; `P10d` gap: no comprehensive model and its benefits/challenges; long-term trial warranted; `P10e` need for empirical work on systematic embedding supporting learning and instructional design.
- **P11 (p.3), study restated and RQ:** `P11a` action research analyzing ChatGPT implementation in an authentic L2 classroom; `P11b` model fostering agency/autonomy, dynamically adaptive; `P11c` embedded in an existing EFL course across pre/during/post-writing, not a short-term practicum; `P11d` expected writing initiation leading to learning gains; `P11e` research question on student engagement with the evolving model.

## Edge types and relations

1. **Containment edges (solid, unlabeled):** section → first paragraph, and paragraph → its content nodes. Relation: "this point is stated inside this paragraph/section."
2. **Paragraph-flow edges (solid, labeled):** P1→P2 (hopes carried forward), P2→P3 (concerns motivate the study), P4→P5, P5→P6, P6→P7, P7→P8, P8→P9, P9→P10, P10→P11. Relation: the paragraph follows from or responds to the previous one; the label gives the connective I read, with source and target pages.
3. **Cross-reference edge (dotted):** P3 -.- P11, "same study restated later."

## What is explicit vs inferred

**Explicit in the passage:**
- The section split, paragraph markers, and page numbers (header and each `[Pn] p.x` tag).
- Every content node's claim, citation, finding, concept, and the RQ wording.
- The contrast moves the text itself signals: hope vs concern (P1/P2), evidence vs its caveat (P5→P6), theory vs empirical study (P7/P8 vs P9), studies vs stated gap (P9/P10).
- P10's gap statements and P11's design that answers them.

**Inferred by me (not spelled out as such):**
- The labels on the flow edges (e.g. "evidence followed by a caveat," "gap motivates the present study") are my reading of the connective tissue; the passage says "as such," "however," "with that said," "overall," and I paraphrased those links.
- The dotted P3 -.- P11 edge: I inferred that the study announced in P3 is the same study described again in P11. The passage never labels this as a restatement, and P3 frames the contribution as AI literacy whereas P11 frames it as agency/autonomy and the RQ.
- The grouping of P7's AI-literature citations under the scaffolding claim (`P7g`→`P7h`) follows the paragraph's own "this line of thinking aligns with…" but the bridge from scholarship to scaffolding need is my synthesis.
- No external methodological framework, terminology, or checklist was imported; labels come only from the text I read.

## Page-marker convention

- **14 nodes** carry an explicit page marker: the root, both section nodes, and the 11 paragraph nodes.
- **10 edges** carry an explicit page marker in their label (the labeled flow edges plus the dotted cross-reference).
- The 49 content nodes inherit their paragraph and page from their parent paragraph node; they are not repeated inline.
