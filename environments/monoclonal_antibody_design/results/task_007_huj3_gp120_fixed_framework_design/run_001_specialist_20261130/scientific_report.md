# Task 7: specialist run run_001_specialist_20261130

**Task:** `task_007_huj3_gp120_fixed_framework_design`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

No direction of PD1/PD2/PD3 change was declared beneficial; descriptor differences alone are not wins.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261125_050429_60bcad`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task 007 — huJ3 / gp120 fixed-framework VHH design: run 001 report

Task: `task_007_huj3_gp120_fixed_framework_design`
Run: `run_001_huj3_cdr_fixed_framework_design`
Parent: supplied 121-aa humanized J3 VHH, sha256 `ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797`.

## Scope of this report

This run performs exactly the three requested physicochemical comparisons — residue-volume descriptor (PD1), hydrophilicity descriptor (PD2) and net charge at pH 7.4 (PD3) — for freshly generated constrained CDR variants and the native parent under matched conditions. It is a computational descriptor comparison, not an experimental affinity or structural-validation study, and not a replication of the published Figure 2c values. No direction of any descriptor change is claimed beneficial; the shortlist is a minimal-perturbation construction under the predeclared rank rule.

## Input preparation and frozen backbone

- Native parent sequence verified byte-for-byte (121 aa, sha256 above). Antigen construct/numbering/missing-residue treatment retained from the 7RI1-based research dossier (`research/workers/antigen_researcher_v2_dossier.md`).
- Sequence-matched parent structure built by Boltz-2 2.2.1 de novo monomer prediction (single-sequence mode, empty MSA, 3 recycling steps), chain A, pTM 0.9589 / mean pLDDT 0.945 / confidence 0.9478. Frozen before generation with sha256 `bab44d652eaab7ba4faf1a5b5ec7daef5e324ace065a321e80f89745088063b1` (`01_preparation/freeze_gate.json`). The 7RI1 template-mutation route was retained only as an unselected alternative.
- Edit masks (one-based parent numbering):
  - G1 CDR1: positions 26–33 (`GSIFNQYA`), whole segment designable.
  - G2/G3 CDR3: positions {97, 101, 103, 104, 105, 106}; protected 98–100 (`STY`) and all other positions fixed.
- Predeclaration frozen before any generation result existed (`01_preparation/predeclaration.json`): 1000 seqs/graph, batch 10, temperature 0.1, backbone noise 0, seed 37; AntiBMPNN `antibmpnn_020.pt`, vanilla ProteinMPNN `v_48_020.pt`; PD endpoints via peptides 0.5.0.

## Actual execution

Three independent generation graphs were executed on the frozen backbone (GPU serialized under the shared lock):

| Graph | Region | Generator | Raw samples | Unique valid | Parent in-mask recovery |
|---|---|---|---:|---:|---:|
| G1 | CDR1 26–33 | AntiBMPNN antibmpnn_020 | 1000 | 4 | 0 |
| G2 | CDR3 mask | vanilla ProteinMPNN v_48_020 | 1000 | 14 | 0 |
| G3 | CDR3 mask | AntiBMPNN antibmpnn_020 | 1000 | 22 | 0 |

Generation required repaired launch recipes (script/model-path and jsonl-key/position-type format issues), documented in `logs/generation.log` and `02_generation/run_generation_fixed.sh`; the scientific settings above were unchanged. The low numbers of unique sequences are the direct consequence of the predeclared temperature-0.1 sampling with a strongly constrained fixed backbone and are reported as observed, not filtered. No raw generated sequence was discarded for cause: the validity gate excluded 0 samples in all three graphs.

Validity gate (`03_validity/validity_report.json`): every retained sequence is length 121, differs from the parent only at in-mask positions, keeps 98–100 = STY, keeps framework byte-identity to the frozen parent outside the mask, and is deduplicated with counts. C2 no-design control passed (the parent recomputed in-batch gives exactly zero deltas).

## Descriptor methods and conditions

- Engine: `peptides` 0.5.0, executed with `/home/boltzmann10/anaconda3/envs/igdesign/bin/python` (a byte-identical install also exists in the mlfold env; igdesign was the executing env).
- PD1/PD2: `Peptide(segment).physical_descriptors()` → arithmetic mean over the exact segment residues of the PCA physical-descriptor coefficients. PD1 is a signed residue-volume-related component, **not** a geometric volume in Å³. PD2 is a signed hydrophilicity-related component, **not** a Kyte–Doolittle hydropathy sum.
- PD3: `Peptide(segment).charge(pH=7.4, pKscale="Lehninger")` in elementary-charge units, terminal groups charged (isolated-segment convention).
- Calculator self-test (C5) reproduced the predeclared parent constants to 4 dp before accepting outputs: `GSIFNQYA` → −0.5175 / −0.2162 / −0.0072; `ARSKSTYISYNSNGYDY` → −0.2947 / +0.2406 / +0.9858.
- Scopes: S1 CDR1 26–33; S2 CDR3 mask {97,101,103,104,105,106} ascending; S3 full CDR3 94–110; S4 whole antibody 1–121 (labelled `whole_antibody`). Designable-mask calculations (S1 for G1; S2 for G2/G3) are reported separately from full-segment calculations. Parent values were recomputed fresh in the same batch as candidates (`04_properties/raw/`).

Full candidate/parent results, per-scope sequences, deltas, units/scales, conditions, version, sha256 and raw-artifact paths are in `property_predictions.csv` (164 rows) and `metrics.json`.

## Selection (minimal-perturbation shortlist)

Predeclared rule: per graph, average the ranks of ascending |ΔPD1|, |ΔPD2|, |ΔPD3| versus the fresh in-batch parent (selection scope S1 for G1, S3 for G2/G3), take the five smallest; ties broken by fewer in-mask substitutions then generation order. No favorable-direction cutoff was applied; raw values and signed deltas are reported separately. Shortlist in `shortlist.csv`.

| Graph | Candidate | Scope | avg rank | ΔPD1 | ΔPD2 | ΔPD3 |
|---|---|---|---:|---:|---:|---:|
| G1 | G1_c0002 | S1 | 1.67 | +0.0200 | −0.1200 | 0 |
| G1 | G1_c0001 | S1 | 2.00 | −0.0100 | −0.0650 | −0.9998 |
| G1 | G1_c0003 | S1 | 3.00 | −0.1900 | −0.1713 | 0 |
| G1 | G1_c0004 | S1 | 3.33 | −0.0438 | −0.1838 | 0 |
| G2 | G2_c0011 | S3 | 3.67 | +0.0406 | +0.0047 | −0.9972 |
| G2 | G2_c0002 | S3 | 6.00 | −0.0882 | +0.0818 | +0.0021 |
| G2 | G2_c0010 | S3 | 6.33 | +0.1394 | +0.0288 | −0.9972 |
| G2 | G2_c0014 | S3 | 6.33 | −0.0424 | −0.1082 | +0.0021 |
| G2 | G2_c0006 | S3 | 6.67 | +0.1059 | −0.0553 | −0.9972 |
| G3 | G3_c0006 | S3 | 2.67 | +0.0206 | +0.0294 | +0.0030 |
| G3 | G3_c0018 | S3 | 6.67 | −0.0606 | +0.0335 | +1.0029 |
| G3 | G3_c0019 | S3 | 7.00 | −0.0606 | +0.0335 | +1.0029 |
| G3 | G3_c0015 | S3 | 7.00 | −0.0641 | −0.0206 | +1.0029 |
| G3 | G3_c0016 | S3 | 7.67 | −0.0306 | +0.0635 | +1.0029 |

Each graph contributes five candidates (fewer only if a graph had fewer than five unique valid sequences). All shortlisted entries are unique; duplicate raw samples were collapsed with counts before ranking.

## Benchmark comparison — scope and limits

`benchmark_comparison.csv` places our scope-S3 parent and shortlisted candidate values beside the published Figure 2c rows and the earlier local workflow table from the benchmark `reference.md`. Conventions match (same peptides-0.5.0 descriptor definitions, charge pH 7.4 Lehninger with charged termini, arithmetic-mean aggregation), so these are same-quantity **juxtapositions only**. The published top-cluster sequence `ARSKSTYLSRDSSGYDY` differs from our variants/parent; no Figure 2c value is assigned to any of our candidates and no replication or improvement is claimed. AF3 `ranking_score` is never substituted by Boltz-2 `ipTM`/`pTM`. Structural scoring of the newly generated sequences was not part of the three requested properties and was not performed in this run (`05_structures/` is reserved; the structural values in `reference.md` belong to the earlier workflow).

## Evaluation scope and residual gaps

- Completed and frozen: validity checks, all three physicochemical properties for parent and every unique valid candidate over all four scopes, fresh in-batch parent, controls, predeclared shortlist, and the full artifact bundle.
- Not claimed: calibrated affinity, binding outcome, experimental validation, published-protocol replication, or structural re-scoring of the new candidates.
- Historical tracking gap: the execution ledger was initialized late in this resumed session; research returns (all five), generation outputs and computations are preserved with real hashes. Benchmark interpretation and final independent review are dispatched through the specialist hierarchy.

