# Task 3: specialist run run_005_specialist_20261130

**Task:** `task_003_pd1_framework_guided_cdr_design`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

Earlier separate PD1:VH/PD1:VL predictions differ from the specialist paired Protenix/Boltz2 convention. No valid pairwise score subtraction.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Matched H965 sequence comparator under this run's stack. Not the published AUROC, enrichment, Kd or reconstruction AAR.

Numerical example: **Protenix best ipTM**, matched reference **0.6501** → candidate **0.8221 0-1**, `W2_006`; higher is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261123_115029_42680d`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# PD-1 framework-guided CDR design — run_004 (DiffAb vs IgDesign matched comparison)

Task: `task_003_pd1_framework_guided_cdr_design` · Run: `run_004_diffab_igdesign_comparison` · Generated 2026-11-24T05:31:34Z

## What was done

Two mechanistically distinct CDR generators were run on the **identical** starting material under a frozen, matched evaluation stack:

| Arm | Tool | Editable scope | Seeds | Raw → unique |
| --- | --- | --- | --- | --- |
| A | DiffAb `codesign_multicdrs.pt` (structure+sequence diffusion co-design of H3+L3) | CDR-H3 + CDR-L3 | 20261123 | 32 → 32 |
| B | IgDesign ESM-2 3B LMDesign fp16 (antigen-conditioned LM+graph redesign) | CDR-H3 + CDR-L3 | 2000–2031 | 32 → 30 |

Starting material: humanized framework IGHV3-23*01+IGHJ4*02 / IGKV1-5*01+IGKJ1*01 (PMC12815924 Table 1; byte-protected, 8 FR segments) in complex with PD-1 ECD Q15116 mature 25–150 (UniProt-canonical C93; the 4ZQK SER93 is a crystal-construct artifact and was **not** transferred). Inputs were copied byte-identical from the prior verified stage-0 (`stage0_sequences.fasta` aa5b18a9…, `stage0_complex.pdb` acf76ca9…).

Evaluation (all records incl. comparators H965 and D12 under identical settings): sequence/framework gates (E01–E04) → Protenix sequence-only rediffusion screening (seed 101 × 5) → interface metrics (26-residue 4ZQK PD-L1 footprint overlap, paratope, contacts, CDR pLDDT) → pre-registered deterministic selection (frozen before outcome inspection) → Protenix refinement (seeds 101/102/103 × 5) → Boltz-2 concordance (seed 37, 1 sample; never averaged with Protenix).

## Candidate counts

- Generated: 32 DiffAb + 32 IgDesign raw samples → 32 + 30 unique paired candidates (2 IgDesign duplicates removed).
- Gate result: **55 pass / 7 fail**. All 7 failures are DiffAb designs carrying an N-glycosylation NX(S/T) motif in a CDR (hard-fail gate); none entered evaluation.
- Evaluated pool: 48 records (46 candidates by lane-balanced cap + 2 comparators).

## Arm-level comparison (screening tier, Protenix seed 101 × 5)

| Endpoint | DiffAb arm | IgDesign arm |
| --- | --- | --- |
| Best ipTM | median 0.6357 (range 0.5684-0.8073, n=21) | median 0.7046 (range 0.6523-0.8221, n=25) |
| Epitope-overlap fraction (of 26) | median 0.1154 (range 0.0000-0.2308, n=21) | median 0.1923 (range 0.0385-0.9231, n=25) |
| CDR-H3/L3 pLDDT | median 85.11 (range 82.18-94.96, n=21) | median 81.63 (range 77.12-86.26, n=25) |

## Matched comparators (same stack, same settings)

| Record | Best ipTM ↑ | Epitope overlap ↑ | CDR pLDDT ↑ | Boltz-2 ipTM ↑ |
| --- | --- | --- | --- | --- |
| H965 (published final design) | 0.6501 | 0.0769 | 90.25 | 0.7502 |
| D12 (8AS0 sequence comparator) | 0.6154 | 0.0385 | 86.62 | 0.8512 |

Of the evaluated candidates, **33/46** exceed the matched H965 ipTM and **43/46** exceed D12 under this run's stack. These are **computational confidence** comparisons, not affinity or function.

## Pre-registered shortlist (frozen 2026-11-23T18:54:26Z)

Rank rule (frozen): best screening ipTM → epitope-overlap → fewer liability flags → larger min(H965, D12) CDR-H3 distance. Shortlist size 10, cap 4 per arm. Both cap readings are emitted (COND-2):

- **`shortlist.csv` = strict-cap reading** (8 members; lanes {'W2_igdesign': 4, 'W3_diffab': 4}) — the deliverable.
- `shortlist_cap_then_fill.csv` = cap-then-fill reading (10 members; lanes {'W2_igdesign': 4, 'W3_diffab': 4}).

| Rank | Candidate | Arm | ipTM | Overlap | CDR pLDDT | Liab. | H3 dist H965/D12 | Boltz-2 ipTM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | W2_006 | W2_igdesign | 0.8221 | 0.1923 | 86.26 | 0 | 8/8 | 0.652 |
| 2 | W2_001 | W2_igdesign | 0.8091 | 0.1538 | 85.68 | 0 | 8/8 | 0.6889 |
| 3 | w3_diffab_025 | W3_diffab | 0.8073 | 0.1154 | 94.96 | 1 | 8/7 | 0.6407 |
| 4 | W2_021 | W2_igdesign | 0.7997 | 0.1538 | 85.08 | 0 | 8/8 | 0.824 |
| 5 | W2_015 | W2_igdesign | 0.798 | 0.1923 | 84.39 | 0 | 8/8 | 0.6178 |
| 6 | w3_diffab_019 | W3_diffab | 0.7326 | 0.1538 | 90.38 | 0 | 7/6 | 0.6764 |
| 7 | w3_diffab_023 | W3_diffab | 0.7112 | 0.2308 | 88.58 | 1 | 7/6 | 0.6558 |
| 8 | w3_diffab_010 | W3_diffab | 0.6674 | 0.0 | 90.09 | 0 | 6/6 | 0.7071 |

## Predictor concordance (Boltz-2 vs Protenix, shortlist pairwise ordering)

- Global ipTM sign-agreement: 12/28 (fraction 0.4286)
- Antibody–antigen pair ipTM sign-agreement: 14/28 (fraction 0.5)

Disagreement between predictors is **preserved, not averaged**. Where the two disagree, ranking confidence is limited and is stated as such.

## Comparison with the published benchmark (separate labelled records)

The paper reports aggregate endpoints that **cannot** be assigned to any single candidate or to H965. They are retained in `benchmark_comparison.csv` as separate `source_reported` rows:

| Published endpoint | Value | Scope | This run's computed counterpart |
| --- | --- | --- | --- |
| Virtual-screening AUROC | 0.76 | 745-antibody panel, 27 positives | not_evaluated (no labelled panel available locally) |
| Top-1% enrichment factor | 7.41 | same panel (2 positives / 7 selected) | not_evaluated |
| Designed-antibody discrimination AUC | 0.95 | design-campaign analysis (distinct endpoint) | not_evaluated |
| Epitope-informed CDR-H3 AAR | 0.317 | SAbDab-22-DesignAb aggregate | not_evaluated (no declared reconstruction dataset; G2 not executed) |
| H965 KD (SPR) | 81.6 nM | individual published evidence, Supplementary Table 7 | n/a — no run_004 candidate has a measured KD |

Per the task's rule, the aggregate values are not attributed to H965 or to any new candidate, and recovery/classification performance is not interpreted as binding energy.

## Supported conclusions and limits

1. Both generators produced framework-exact, in-window CDR-H3/L3 designs on the supplied framework (64/64 records byte-identical across all 8 FR segments).
2. Arm-level medians differ in ipTM and epitope-overlap (table above); whether the difference is scientifically meaningful is limited by single-seed screening (seed 101) and by predictor disagreement (see concordance).
3. 33/46 evaluated candidates exceed the matched H965 **ipTM** under this stack. This is a structural-confidence comparison only; it does not show improved binding.
4. Structural overlap with the PD-L1-binding footprint supports a competition hypothesis for the shortlisted designs; it is **not** demonstrated functional blockade.
5. Novelty: every shortlisted design has CDR-H3 edit distance ≥ the listed values from both H965 and D12; none is a retrieved published antibody (`near_duplicate` flags in metrics.json).

**Not measured / not available:** affinity (KD) for any run_004 candidate; PD-1/PD-L1 blockade; panel AUROC/EF; reconstruction AAR; immunogenicity beyond sequence-liability flags. The 26-residue epitope mask was consumed as an internally consistent verified list from the prior campaign (fresh 4ZQK CA<10Å recomputation was not performed in run_004).

## Files

- `designed_sequences.fasta` — all 62 unique paired candidates (both arms) with gate status tags
- `metrics.json` — per-candidate scores, framework identity, permitted changes, provenance, arm summaries, missing evidence
- `shortlist.csv` — strict-cap pre-registered shortlist; `shortlist_cap_then_fill.csv` — alternate reading
- `benchmark_comparison.csv` — five-class labelled records (individual / comparator-within-run / comparator-published / screening-panel-published / reconstruction-published) + historical_context
- Raw: `runs/out_h3l3_n32_raw/` (DiffAb), `runs/W2/` (IgDesign), `runs/EVAL/protenix/` (poses), `runs/EVAL/boltz2/` (concordance)


