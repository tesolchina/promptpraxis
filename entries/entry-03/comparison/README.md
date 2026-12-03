# The three-arm comparison

One passage, three ways of turning it into a structure. The question is what an expert contributes that a competent
prompt does not, and the axis is what counts as structure, not how a diagram looks.

| File | What it is |
|---|---|
| [`preregistration.md`](preregistration.md) | Design, scoring rules, predictions and both null results, written and committed before any arm ran (commit `0a7a349`). |
| [`passage.md`](passage.md) | The passage, paragraph by paragraph: page range, word count, opening and closing words. The text itself stays local because the article is paywalled. |
| [`rubric.md`](rubric.md) | The six scoring codes and the counting rules. |
| [`results.md`](results.md) | What happened, what it changes for the entry, and what is still unresolved. |
| [`scores.md`](scores.md) | The blind scorer's sheet, cell by cell, with the unmasking key at the top. |
| [`arm-a-clean/`](arm-a-clean/) | **A · baseline.** The passage and one instruction, nothing else. |
| [`arm-b/`](arm-b/) | **B · scholar-seeded.** The passage, Simon's narrated reading, and the skill. |
| [`arm-c/`](arm-c/) | **C · other reader.** A stance (agency, identity, ownership, intertextuality), that reader's own narration, then the skill. |
| [`arm-a/`](arm-a/) | **Probe, not the baseline.** The first baseline was given the scoring criteria in its own self-check; kept as a separate unregistered probe. |

Each arm folder holds `prompt.md` (the instruction, verbatim), `map.mmd` with `map.svg`, and its own notes; B and C also
hold `anchors.md`, the row-per-node table of page and quote. Compare the arms by reading `map.mmd` side by side and
checking one node against `passage.md`; the results file says which relations actually differ.

Nothing here reproduces the article. The DOI is https://doi.org/10.1016/j.jslw.2026.101387 and the file is not in the
repository.
