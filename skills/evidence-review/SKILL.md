---
name: evidence-review
description: Independently verify a multi-repository delivery before acceptance, especially after a failed check and correction.
---

Compare each HEAD with its requested base. Inspect untracked files and check that changes stay inside assigned paths.
Read the acceptance criteria before the authors’ conclusions. Inspect each command before rerunning it on the exact revisions in the authorized environment.
For a fix, confirm that the original defect would fail the check and that assertions remain active.
Report revision, command, outcome and reproducible discrepancies per criterion. Distinguish local checks, doubles and remote CI. Flag missing evidence. Do not merge.
