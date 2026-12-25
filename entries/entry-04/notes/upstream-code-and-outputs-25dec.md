# Upstream code structure, data/EDA, and output papers (25 Dec 2026)

Verified against shallow clones on this VM (`ais-clone` = v1, `ais-v2` = v2) and the
upstream READMEs plus the Sakana AI public announcement. Do not write numbers or
titles below unless traced back to this note.

## Code layout — v1 (template-based, aider coder)

Repo: https://github.com/SakanaAI/AI-Scientist

- `ai_scientist/`: `generate_ideas.py`, `perform_experiments.py`, `perform_writeup.py`,
  `perform_review.py`, `llm.py`, `utils.py`, `fewshot_examples/`.
- Top-level entry `launch_scientist.py`: generate ideas → novelty check → loop over
  novel ideas → experiments → writeup → review (optional improvement).
- `templates/`: official paper templates are NanoGPT, 2D Diffusion, Grokking; the other
  checked-in templates (MACE, mobilenetV3, nanoGPT_lite, probes, seir, sketch_rnn,
  tensorf, earthquake-prediction, nanoGPT) are community contributions.
- Each template carries `experiment.py`, `plot.py`, `prompt.json`, `ideas.json`,
  `seed_ideas.json`, `latex/`.
- `data/`: `enwik8`, `shakespeare_char`, `text8` — each only a `prepare.py`; the actual
  character-level text set is prepared at run time, not committed.

## Code layout — v2 (template-free, agentic tree search)

Repo: https://github.com/SakanaAI/AI-Scientist-v2

- Entry `launch_scientist_bfts.py`; `ai_scientist/`: `perform_ideation_temp_free.py`,
  `treesearch/agent_manager.py`, `treesearch/perform_experiments_bfts_with_agentmanager.py`,
  `treesearch/journal.py`, `treesearch/parallel_agent.py`, `perform_plotting.py`,
  `perform_writeup.py`, `perform_llm_review.py`, `perform_vlm_review.py`, `vlm.py`,
  `tools/semantic_scholar.py`.
- Flow: topic Markdown (Title / Keywords / TL;DR / Abstract) → ideation JSON →
  AgentManager best-first tree search (stages 1–4) → plotting → writeup → text review +
  VLM figure review. Tree search is built on the AIDE project (WecoAI/aideml).
- `bfts_config.yaml`: `data_dir: data`, `num_syn_datasets: 1`, `copy_data: True`,
  `exec.timeout 3600`s, `num_workers 4`, stage caps `stage1=20` etc.; report model gpt-4o.
- Optional real dataset reference via `--add_dataset_ref`; novelty check and citations
  go through Semantic Scholar (optional API key).

## Data and EDA in the upstream system

- No standalone front-loaded EDA / data-exploration stage in either version (matches the
  pipeline-mapping note). Data inspection happens inside experiment nodes: code run,
  plotting, VLM/LLM critique — not as a separate human EDA step.
- v1 works inside a human-authored scaffold; the data are small character-level text sets
  prepared by the template. v2 takes a broad topic description plus an optional dataset
  reference; the tree search analyzes data as experiments run.

## Output papers

### v1 sample papers (committed in `example_papers/`, PDF included)

1. DualScale Diffusion: Adaptive Feature Balancing for Low-Dimensional Generative Models
2. Multi-scale Grid Noise Adaptation: Enhancing Diffusion Models For Low-dimensional Data
3. GAN-Enhanced Diffusion: Boosting Sample Quality and Diversity
4. DualDiff: Enhancing Mode Capture in Low-dimensional Diffusion Models via Dual-expert Denoising
5. StyleFusion: Adaptive Multi-style Generation in Character-Level Language Models
6. Adaptive Learning Rates for Transformers via Q-Learning
7. Unlocking Grokking: A Comparative Study of Weight Initialization Strategies in Transformer Models
8. Grokking Accelerated: Layer-wise Learning Rates for Transformer Generalization
9. Grokking Through Compression: Unveiling Sudden Generalization via Minimal Description Length
10. Accelerating Mathematical Insight: Boosting Grokking Through Strategic Data Augmentation

All are ML / neural-network directions (diffusion generative, grokking, transformer
training, character-level LM).

### v2 peer-reviewed outcome

- Three fully autonomous manuscripts were submitted to the ICLR 2025 workshop
  "I Can't Believe It's Not Better (ICBINB)", double-blind, with workshop/ICLR consent and
  UBC IRB approval.
- One passed: **"Compositional Regularization: Unexpected Obstacles in Enhancing Neural
  Network Generalization"** — a negative result on novel regularization methods for
  compositional generalization; average reviewer score 6.33, above the acceptance threshold.
- Announcement: https://sakana.ai/ai-scientist-first-publication/
- v2 technical report: arXiv:2504.08066 / https://pub.sakana.ai/ai-scientist-v2/paper/
- v1 system paper: arXiv:2408.06292 (Lu et al., 2024); the Nature 651, 914–919 (2026)
  article is the journal version cited in this project's main reference.

## Caveats for the write-up

- The upstream run needs NVIDIA GPU + PyTorch for templates that train neural networks;
  the orchestrating system itself is CPU + API calls. Our slice is a CPU-computable
  simulation and does not replicate upstream results.
- Output-paper titles and scores above are upstream outcomes, not claims about our slice.

## Third-party Gemini-generated v2 explorer (read 25 Dec 2026)

- Shared conversation: "AI Scientist Explorer", https://share.gemini.google/NMIZOF7TeIP5 (redirects to
  gemini.google.com/share/3eaefb93f346a4c6a620545331082872). Created 24 Dec 2026, published 25 Dec 2026.
- Prompt asked Gemini to review the public SakanaAI/AI-Scientist-v2 repo and produce a single-file
  interactive HTML that visualizes module structure and how the modules work together.
- What the explorer reportedly contains (per the Gemini chat body, not independently audited):
  - horizontal cyclical architecture flow with animated data-packet pulses;
  - a four-stage Best-First Tree Search (BFTS) simulator with play/step/reset/speed controls;
  - a live node inspector drawer; a repository map with file paths; Code/Preview tabs.
  - A second round fixed simulation controls and text overlap (1260x560 SVG viewBox, pill edge labels).
- Boundary: this is a third-party generated aid. Its module labels and flow are NOT part of our own
  audit. The verified upstream facts in this note come from the cloned code, the upstream README and
  official announcements. The explorer link is attached to the blog outline only as an external
  visual aid; do not cite its labels as verified upstream facts.
- Note: the share page loads in the built-in browser without an account; from the VM the direct
  gemini.google.com connection timed out (network reachability), so content was read from the
  built-in browser session, not the VM HTTP fetch.
