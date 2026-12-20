# Entry 05 — scope decision: the biology case (20 Dec 2026)

Status: proposal, pending Simon's decision. Written without any project data,
identifiers, collaborator names or counts — deliberately, and for the reason in §1.

## 1. Why the real project stays out

The biology work behind this thread sits on a collaborator's unpublished study. The
shortlist of candidate regulators is itself a finding, and the study's shape (group
labels, matrix size, replicate structure) is enough to identify the project even if
names are stripped. None of it goes into this public repository, the blog, or any
reader-facing artifact.

- The pre-analysis inspection note that had been committed on 19 Dec was removed on
  20 Dec for this reason. Its reusable part — what must be confirmed before any
  analysis, and the boundary memo — survives in §4 below, stripped of identifiers.
- Removal from the working tree does not remove it from git history. See §5.
- Minimum bar if the project is ever mentioned in public: the collaborator's written
  consent, and then only as "an unpublished study in collaboration", with no numbers,
  no group labels, no candidate names.

## 2. What can go in: the public-data blind benchmark

The benchmark run on a published, openly available transcriptome study is the part
that is publishable, and it is the stronger story:

- input, matrix and annotation are all public; a reader can rerun the same routine
- the comparison is retrospective and blind: our routine predicts first, the published
  wet-lab results are opened only afterwards
- the first run did **not** clear the bar — network membership overlapped the published
  network partly, top-of-list enrichment was weak, and of three published validated
  regulators one was missed by annotation coverage, one ranked mid-list, one could not
  be located in the matrix at all
- the shortfall is attributable to a listable set of causes: TF annotation read off
  protein product names only, no alias-to-ID map, module score as a coarse proxy,
  no FDR or permutation test, different sample structure, and pathways that only
  partly align with the paper's

That is the same shape as Entry 03: a written routine, a checkable object, a human
who judges. It also earns the invitation in Entry 05 instead of asserting it.

## 3. Structural risk

Entry 05 currently asks readers to try the pipeline from Entry 04. The biology work is
a different argument: we tested our own routine against published results. Both cannot
carry equal weight in one entry.

Two options:

- **A (proposed)** — Entry 05 keeps the invitation and gains one worked-example
  section on the public benchmark. One sentence joins them: we submitted a routine of
  our own to the same kind of test we are asking readers to run, and the first run did
  not clear the bar.
- **B** — the benchmark becomes its own entry (06), and Entry 05 stays a pure
  invitation.

## 4. Boundary memo (reusable, no identifiers)

- Co-expression is association: no direction, no causal claim, no "master regulator"
  wording.
- Candidates are hypotheses for wet-lab testing; the entry must say so wherever a
  shortlist appears.
- Things that must be confirmed before any real-data analysis: what each group is and
  which group is the control; where the pathway gene sets come from; whether an
  official gene-ID/annotation file exists; whether raw counts can be supplied.
- Tools that need sequence or genome input cannot be run on an expression matrix alone;
  say so rather than implying they were used.
- A model asked to check annotations produces a simulated check, not a human
  verification and not experimental evidence — label it as such on the page.

## 5. Exposure and follow-up

The removed note is still reachable in public git history (commit `a0d91f0`,
19 Dec 2026). Options, in increasing cost:

1. leave it — history is rarely browsed, but it is public and indexed;
2. rewrite history to drop that commit and force-push — irreversible for every clone,
   needs Simon's explicit go-ahead;
3. contact GitHub support to purge cached views of the commit.

Decision pending. Nothing else in the repository was found to carry project data.

## 6. Cost if option A is taken

One section plus one figure (top-N hit curve, or the rank position of the published
regulators). About a day. Entry 05 is still at outline stage, so the 30 Jan slot holds,
provided the benchmark can be rerun from the public source rather than from the local
working directory.
