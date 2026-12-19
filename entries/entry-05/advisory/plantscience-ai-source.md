# PlantScience.ai — verified source note (Entry 05 biology route clue)

## Verified citation

- Yu H, Zhou S, Huang M, Ding L, Chen Y, Wang Y, Ren Y, Cheng N, Wang X, Liang J;
  John Innes Centre and The Sainsbury Laboratory Collaboration; Zhang H, Ding Y, Li K.
  **PlantScience.ai: An LLM-powered virtual scientist for plant science.**
  *Molecular Plant* 2026 May 4;19(5):1117–1123. Epub 2026 Mar 20.
  DOI: [10.1016/j.molp.2026.03.010](https://doi.org/10.1016/j.molp.2026.03.010) ·
  PMID: [41865244](https://pubmed.ncbi.nlm.nih.gov/41865244/) ·
  tool: <https://plantscience.ai>
- Full text PII: S1674-2052(26)00080-8 (Elsevier).

## What the system is (from abstract + AutoSKG slide)

- An LLM-powered virtual plant scientist built on an automated scientific knowledge
  graph construction pipeline (AutoSKG):
  1. Corpus Acquisition and Preprocessing
  2. Biological Entity Extraction
  3. Entity Relation Identification
  4. Knowledge Graph Construction
- Continual update feeds new literature into the Plant Science Knowledge Graph (PSKG);
  the agent answers with citation awareness, grounding responses in primary sources.
- Keywords: AutoSKG, knowledge graph, LLM, RAG, plant biology, plant virtual scientist.
- Claimed positioning: expert-level plant-biology reasoning with scholarly rigor;
  benchmarked against general-purpose LLMs (accuracy, factuality, relevance) per the
  Cell Press collection note — benchmark details to check in the full text before the
  entry repeats them.

## Scope boundary — what the abstract does NOT claim

- The abstract describes **literature/knowledge-graph retrieval with citations**. It does
  **not** describe uploading a user's own transcriptomic/genomic/proteomic/metabolomic
  datasets for analysis, nor generating experimental results.
- A meeting remark that "you can put our own transcriptome data in and the AI analyzes
  it and draws conclusions" is **not supported by the abstract**; treat as unverified
  until checked against the tool UI or the paper's data-availability section. Do not
  repeat that claim in the entry.
- The department-head idea described in the same conversation — learning public
  multi-omics datasets (transcriptome/genome/proteome/metabolome) to find general
  rules — is a different research direction (omics data analysis / modeling), not the
  literature-KG route PlantScience.ai takes. Keep the two separate in any outline.

## Relation to the DeepSeek advisory (entry-05/advisory/deepseek-answer.md)

- PlantScience.ai sits in the high-transfer **literature retrieval / idea / writing**
  module, not the experiment module. Its outputs are literature retrieval; per the
  advisory they still must be reviewed against primary sources and must not be treated
  as evidence of an effect.
- It is not a text-level simulated experiment and does not generate synthetic data, so
  it does not raise the fabrication guards discussed in the advisory — but any entry
  showing its answers should keep the citation trace visible.

## Open checks before publication

- Does the tool accept private user datasets? (tool UI / full text methods)
- What exactly do the benchmark numbers compare, and on whose expert judgements?
- License / free academic use terms for showing its interface in the entry.
