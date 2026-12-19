# Advisory brief — prefer pre-LLM traditional ML tools over LLM token spend?

## Context (facts only)

A public blog series explores agentic AI for research workflows. A planned biology
entry considers remixing an end-to-end AI research pipeline for a plant-science topic.
The proposer's working hunch:

- Where possible, prefer machine-learning tools that existed before large language
  models (classic statistical/ML methods and established bioinformatics tools).
- Reason given: these demand less compute and avoid the per-token cost of LLM calls;
  the tradeoff in compute/token spend looks lower than going through an LLM.
- Caveat the proposer already raised: whether such a tool actually applies depends on
  the specific task.

## Question

Assess this hunch methodologically. Where does it hold, where does it need qualification,
and what is the honest tradeoff between the two routes for biology/omics work?

## Please address, in this order

1. **Where the hunch holds**: task types where pre-LLM traditional ML and established
   bioinformatics tools are the mature, cheap, defensible choice (e.g., structured
   prediction, clustering, differential analysis, enrichment, dimensionality reduction,
   association/rule mining). What each can justify.
2. **Where it needs qualification**: task types where traditional ML does not apply or
   underperforms, where LLM-assisted work is unavoidable, and the hidden costs of the
   traditional route (expertise, tuning, validation, small-sample instability, p≫n
   omics settings).
3. **Cost comparison, separated by kind**: raw compute, per-token API spend, human
   expertise/judgment time, interpretability, reproducibility. Do not conflate these.
4. **Division of labour** for a biology remix: what the LLM/agentic layer should own
   (literature, scripting, writing, orchestration) versus what should stay on
   traditional ML / established tools (data analysis, results, prediction).
5. **Switch conditions**: when to stay on traditional tools, and when the task forces
   the LLM route; what to check before claiming one route is "cheaper" for a given task.

## Constraints on your answer

- Read-only advisory: do not write code, do not propose page structure.
- Do not invent citations, papers, benchmarks, or statistics. Describe methodological
  conventions in general terms.
- Mark points where the answer depends on assumptions or evidence is thin.
- Neutral tone; do not endorse the hunch ahead of assessing it.
