# Advisory brief — candidate TF-prioritization case for the biology remix

## Context (facts only, anonymized)

A plant-science collaborator has a real, unpublished student project that could serve
as the worked example for the biology remix in the blog series. The setup:

- Several groups of transcriptomic samples; each group has expression values for tens
  of thousands of genes. The expression matrix currently lives in spreadsheets.
- Goal: shortlist a few transcription factors (TFs) that may jointly regulate two
  metabolic pathways. A plant has at least several hundred TFs; the open problem is
  which candidates are worth taking to wet-lab experiments.
- This is a live student project, so the real data and identities must not appear in
  any public blog artifact. If the computational route works, the public entry would
  swap the real numbers for a dummy example that demonstrates the same workflow.

## Question

Assess the methodological feasibility of this case, and how it should be presented
publicly. Address in this order:

1. **Standard computational route**: what an established omics/traditional-ML workflow
   would look like from a spreadsheet expression matrix to a shortlist of candidate
   TFs jointly linked to two pathways. Name the typical steps and the established
   tool families, at a general level (no invented package versions or benchmarks).
2. **Data prerequisites**: what the matrix must contain (groups/conditions, replicates,
   normalization state, pathway gene sets, TF annotation list) for each step to be
   defensible; what cannot be done if a prerequisite is missing.
3. **Where LLM/agentic assistance adds value** in this workflow, and where it must stay
   out (analysis, statistics, candidate selection should remain on established tools).
4. **Evidentiary limits**: what co-expression or association evidence can and cannot
   claim about regulation; cautions for multiple testing, small samples, annotation
   gaps; the role of wet-lab validation.
5. **Public dummy-example boundary**: how to build a synthetic/dummy matrix that
   demonstrates the same workflow without leaking the real project; what the public
   entry may and may not claim about the dummy run; how to keep the real project
   separate from the public artifact.
6. **Feasibility flags**: conditions under which this case is a good worked example,
   and conditions under which it should be dropped or replaced by a simpler example.

## Constraints

- Read-only advisory: no code, no page structure.
- No invented citations, statistics, or package benchmarks.
- Mark assumptions and evidence-thin points explicitly.
- Neutral tone; do not endorse the case ahead of assessment.
