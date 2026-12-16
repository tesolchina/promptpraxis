# Process pipeline visuals — Entry 03

The two narrative beats that must be diagrams, not prose descriptions. These are
process pipelines; the existing `demo/` and `skill/runs/` SVGs are static output
maps and do not replace them.

- **Beat 1 — distillation** (`beat1-distillation.mmd` / `.svg`): one human reading
  of Jwa (2027) — PDF, recording, video script — is distilled by the AI into the
  written `intro-mapper` v1.2 routine. Source record: `demo/claims-check.md`,
  `skill/SKILL.md`, `transcript-walkthrough-13dec.md`.
- **Beat 2 — application** (`beat2-application.mmd` / `.svg`): the written skill
  file plus a new paper PDF runs the routine steps 0–7 and returns a checkable
  artefact set. Real deposits: `skill/runs/jiang-2026-jeap/`,
  `skill/runs/dong-2026-linged/`. Co-author runs are rhetoric mappings only, not
  third-party validation.

Render with `mmdc -i <file>.mmd -o <file>.svg -b white`.
