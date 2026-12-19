# Advisory brief — end-to-end research pipeline transfer to a wet-lab biology topic

## Context (facts only)

A public blog series documents experiments with agentic AI for research workflows.

- Entry 4 will walk through a March Nature paper's end-to-end research pipeline:
  forming the idea, running experiments, writing the manuscript, and going through
  review. That paper's experiments were computational and run on a computer.
- Entry 5 plans to translate the same pipeline to a biology topic, with students
  and a teacher-advisor as collaborators.
- In biology, the experimental bench work cannot be implemented as code. The
  proposed adaptation is to use AI around the non-bench parts: assisting
  experiment design, drafting reports, recording data, and describing the whole
  process in text. The early (idea/literature) and late (writing/manuscript)
  modules may still transfer; the experiment module is the uncertain part.

## Question

The open question: if an LLM simulates an experiment in text and generates some
data, what value or reference meaning could those generated outputs have for real
research? This is **not** presented as real data, and fabrication is not the
intent. We want a methodological read, not an implementation.

## Please address, in this order

1. **Legitimate roles** for text-level simulated experiments and LLM-generated
   data in or around research. For each role, state its epistemic status: what it
   can and cannot justify. Cover at least: hypothesis exploration and planning,
   pilot/rough orientation, tool or pipeline testing, teaching and demonstration,
   drafting templates, and any other defensible use you identify.
2. **Prohibited roles**: where generated numbers must never stand in for real
   observations, and what counts as misleading even when labelled synthetic
   (e.g., drawing statistical inferences from them, presenting them as evidence of
   an effect, reusing them as downstream inputs to real analyses).
3. **Guardrails for a public blog claim**: how to phrase the biology adaptation
   so readers do not overread the role of generated data; what disclosures and
   boundaries are needed; where real data and validation against real data remain
   required.
4. **Cross-discipline transfer risks**: moving from a computational paper (experiments
   run by code) to wet-lab biology (bench work). Identify which pipeline modules
   transfer plausibly, which do not, and where the analogy breaks down.
5. **Switch conditions**: under what conditions the biology adaptation should drop
   the "simulate experiment + generate data" idea entirely, and keep only the
   text/design/writing support.

## Constraints on your answer

- Read-only advisory: do not write code, do not propose page structure.
- Do not invent citations, papers, or statistics. If a point relies on a specific
  methodological convention, describe it in general terms.
- Mark any point where the evidence is thin or the answer depends on assumptions.
- Keep the tone neutral; do not endorse the idea ahead of assessing it.
