# Answer key sources and provenance

Each answer key in this folder was extracted from a supplementary or main-text table of the
source study's publication, then checked against the study's deposited data before the task was
accepted. This file records where each key came from and what was done to it.

**Evidence type.** These keys are a retrospective literature comparison. They record what one
group of authors reported, not independently established ground truth. An agent that analyses the
same data competently but differently can disagree with a key and still be correct.

## Key to task mapping

| Key file | Used by | Study | Source table |
| --- | --- | --- | --- |
| `metab_01_key.csv` | TASK-001, TASK-002 | MTBLS15531 | Supplementary Table S1A (NC vs R) |
| `metab_02_key.csv` | TASK-003 | MTBLS15855 | Supplementary Table S2 (day 0 vs day 5) |
| `metab_03_key.csv` | TASK-004 | MTBLS15531 | Supplementary Table S1B (R vs RB) |
| `metab_04_urine_key.csv` | TASK-005 | MTBLS15779 | Table 2 |
| `metab_04_serum_key.csv` | TASK-005 | MTBLS15773 | Table 1 |
| `metab_05_keyA.csv` | TASK-006 | MTBLS15531 | Supplementary Table S1B (R vs RB) |
| `metab_05_keyB.csv` | TASK-006 | MTBLS15531 | Supplementary Table S1C (ABX-R vs ABX-RB) |
| `metab_10_claims.csv` | TASK-007 | MTBLS15833 | Main-text claims on glycolytic intermediates |

`metab_01_key.csv` is shared by TASK-001 and TASK-002, which run the same comparison with and
without the authors' method prescribed. `metab_03_key.csv` and `metab_05_keyA.csv` derive from the
same source table, used for different purposes.

MTBLS15779 and MTBLS15773 are reported in a single publication covering both biofluids, which is
why both of TASK-005's keys trace to one paper.

## Publication details

From `study_papers.csv`, resolved via Europe PMC during dataset discovery.

| Accession | Journal | Year | DOI | PMID | PMCID |
| --- | --- | --- | --- | --- | --- |
| MTBLS15531 | Frontiers in Pharmacology | 2026 | 10.3389/fphar.2026.1846463 | 42984618 | PMC13730847 |
| MTBLS15855 | Foods | 2026 | 10.3390/foods15203761 | 42940399 | PMC13704340 |
| MTBLS15779 | Frontiers in Pharmacology | 2026 | 10.3389/fphar.2026.1977148 | 43053957 | PMC13777670 |
| MTBLS15773 | Frontiers in Pharmacology | 2026 | 10.3389/fphar.2026.1977148 | 43053957 | PMC13777670 |
| MTBLS15833 | Nature Communications | 2026 | 10.1038/s41467-026-78866-2 | 43069260 | PMC13789873 |

MTBLS15779 and MTBLS15773 share one publication, which reports both biofluids. That is why both
of TASK-005's keys trace to a single paper and why TASK-005 supplies two accessions.

All five studies were published in 2026.

## Transformations applied during key preparation

**`metab_02_key.csv` is direction-flipped.** The source table reports fold change as day 0 / day 5,
while the task asks for day 5 / day 0. Every `log2_fold_change` was negated and every direction
label swapped when the key was built. Without this the key would be inverted relative to the task.
No other key was flipped.

**m/z and chemical formula were carried across** from the source tables into the keys, so that
metabolite matching can fall back on mass and formula when names differ between the publication
and the deposited assignment files.

**`metab_10_claims.csv` was narrowed during preparation.** The candidate claim set originally
covered more metabolites, but pyruvate and the acylcarnitines had empty value columns in the
deposited data and acetyl-CoA was absent entirely. Only the three glycolytic intermediates that
could be tested were retained.

## Verification performed before acceptance

Every key was checked against the deposited data before its task entered the benchmark. The checks
were: whether the named metabolites are present in the deposited assignment files; whether their
abundance columns are populated; whether the direction of change agrees when the comparison is
recomputed from the deposited values; and whether the reported counts are consistent with what the
data supports.

Counts were also checked against the publication after key preparation:

| Key file | Expected up | Expected down |
| --- | --- | --- |
| `metab_01_key.csv` | 212 | 123 |
| `metab_02_key.csv` | 510 | 277 |
| `metab_03_key.csv` | 424 | 339 |
| `metab_05_keyB.csv` | 177 | 152 |

## Candidates rejected by these checks

Four candidate tasks failed verification and are not part of this benchmark. They are recorded in
`STATUS.md`.

One finding affects a key that was retained. For MTBLS15779 and MTBLS15773, the published lists of
significant metabolites do not reproduce from the deposited data: 2 of 85 urine metabolites reach
significance on raw data and 1 of 85 after PQN normalization. TASK-005 is therefore scored on
presence, direction and ranking rather than on overlap with the published list. See
`definitions/TASK-005.json` and `evaluation/SCORING.md`.
