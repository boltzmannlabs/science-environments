# Task 17: specialist run run_001_specialist_20261130

**Task:** `task_017_tnfrsf9_igdesign_cdr_redesign`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Matched local AF2-multimer native control; published ABB2/ABB3/ESMFold rows remain different-protocol context.

Numerical example: **AF2-multimer HCDR123 scRMSD**, matched reference **1.2873** → candidate **0.92 angstrom**, `hcdr123_rank2`; lower is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261128_052008_e63d41`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Report — task_017_tnfrsf9_igdesign_cdr_redesign

Run `run_001_subagent_20261128T051639Z`. TNFRSF9 / 4-1BB: reference-conditioned heavy-chain CDR redesign of Utomilumab.

## 1. Reference construct and chain/residue map

- Antibody: Utomilumab, anti-human TNFRSF9 (4-1BB), paired VH + lambda VL.
- Structure: PDB 6MI2 (Utomilumab Fab / 4-1BB complex), hash `13bfd67747ff4e9e2fe978c72218b8bc59b06979a7189f5464962450fa847530`.
- Entity map: entity1 VH = chains A,D; entity2 lambda VL = B,E; entity3 antigen = C,F. Canonical evaluation complex = A(VH)+B(VL)+C(antigen); D/E/F are separate ASU copies and are never mixed.
- Source CSV `Utomilumab-TNFRSF9.csv` hash `5b805d1ee43902b4f0a8520085fb1c2921776f4d8620b70ff046789b4525619c` (matches benchmark pin).
- Variable domains (0-based within IgDesign's IMGT fwr1..fwr4 truncated chain): VH 116 aa, VL 109 aa. Native heavy CDRs: HCDR1 `GYSFSTYW` (25..32), HCDR2 `IYPGDSYT` (50..57), HCDR3 `ARGYGIFDY` (96..104).
- Two edit scopes declared before generation and kept separate: `hcdr3_only` (HCDR3 mask only) and `hcdr123` (union of HCDR1/2/3). Entire VL, VH framework, loop lengths, backbone conditioning and antigen identity are protected.

## 2. Methods performed

1. Input verification: all pinned hashes verified; chain map and CDR positions cross-checked against 6MI2 and the source CSV (`inputs/execution_records/verified_inputs.json`). Frozen protocol in `STAGE_MANIFEST.md` before any generation.
2. Masked native reconstruction with IgDesign at exact commit `70431eef0afa` (LMDesign + ProteinMPNN), one model checkpoint (`igdesign_acvr2b_holdout.ckpt`; only cached checkpoint, target specificity undocumented). Both scopes: 10 decoding orders x 10 PMNN x 1 LM = 100 samples, seed 0, temperatures 0.5/0.5, independent_loss true, fp16 (memory-safe on RTX 3090, under the shared GPU lock). VL preserved (`predict_light_chain=false`), antigen-conditioned (`condition_on_antigen=true`).
3. Runner compatibility amendment: torch 2.15 defaults `weights_only=True`; the trusted local Lightning checkpoint needs `weights_only=False`. The one-line interface fix is documented in `research/runner_compatibility_amendment.md`; no scientific setting changed. Failed attempt logs preserved.
4. Per-CDR amino-acid recovery (AAR) computed by `code/compute_aar.py`: 1-shot = declared sample index 0; best-of-100 = max over the 100 samples; separate rows and native sequence retained in evaluator.
5. Structural consistency: Boltzmann `Multimer_Structure_Prediction` (ColabFold alphafold2_multimer_v3, 5 models, no templates, rank_001), antigen-free paired VH+VL Fv, reference plus six candidate folds under identical settings. Native job IDs in `raw/af2_jobs.json`; structures in `structures/`. `code/compute_scrmsd_run.py` computes CA scRMSD over HCDR1/2/3, union HCDR123 and Fv after one framework Kabsch fit, with predicted-VH sequence-identity assertions. All seven models passed identity after relabelling one as-submitted sequence (below).
6. Candidate ranking: dedupe by CDR triple, rank within scope by IgDesign independent cross-entropy (lower better); structural values are descriptive own-protocol context. Released predictor rows retained separately as source-reported positive controls.

## 3. Numerical results

### 3.1 Native recovery (AAR, fraction; higher better)

| Scope | Rule | HCDR1 | HCDR2 | HCDR3 | Best single total |
| --- | --- | --- | --- | --- | --- |
| hcdr3_only | 1-shot (n=1) | — | — | 0.889 | 0.889 |
| hcdr3_only | best-of-100 (n=100) | — | — | 0.889 | 0.889 |
| hcdr123 | 1-shot (n=1) | 0.750 | 1.000 | 0.778 | 0.840 |
| hcdr123 | best-of-100 per-CDR max (n=100) | 0.875 | 1.000 | 0.889 | 0.880 (idx 1) |

HCDR2 is recovered exactly in all 100 HCDR123 samples. HCDR3 is never recovered exactly; the consistent substitution is E for Y at the 4th position (best `ARGEGIFDY`, 8/9). These are computational recovery values; no affinity or functional claim follows.

### 3.2 Candidate shortlist

34 distinct HCDR3-only and 90 distinct HCDR123 CDR triples were generated. Top-ranked per scope:

| Scope | HCDR1 | HCDR2 | HCDR3 | Mutations | Independent loss |
| --- | --- | --- | --- | --- | --- |
| hcdr3_only rank1 | GYSFSTYW | IYPGDSYT | ARGAGVFDY | 2 | 0.329 |
| hcdr3_only rank2 | GYSFSTYW | IYPGDSYT | ARGEGVFDY | 2 | 0.367 |
| hcdr3_only rank3 | GYSFSTYW | IYPGDSYT | ARGAGIFDY | 1 | 0.382 |
| hcdr123 rank1 | GYTFTNYW | IYPGDSYT | ARGEGVFDY | 5 | 0.282 |
| hcdr123 rank2 | GYTFSNYW | IYPGDSYT | ARGEGVFDY | 4 | 0.287 |
| hcdr123 rank3 | GYTFTDYW | IYPGDSYT | ARGEGVFDY | 5 | 0.293 |

Full 21-entry table (reference + top 10 per scope) with per-candidate sequence hashes in `shortlist.csv`; complete paired VH/VL records in `designed_sequences.fasta`.

### 3.3 Structural consistency — executed own protocol (Angstrom, lower better)

All models sequence-verified against the submitted design. Job 5 was submitted with the hcdr3_only_rank3 sequence instead of the intended hcdr123_rank1 sequence; it was relabelled `hcdr3_only_rank3_replicate` from its actual folded sequence identity and is reported as a genuine replicate, not as an HCDR123 candidate.

| Fold | HCDR1 | HCDR2 | HCDR3 | HCDR123 | Fv | seq_match |
| --- | --- | --- | --- | --- | --- | --- |
| reference (control) | 1.0602 | 0.6226 | 1.8053 | 1.2873 | 1.1382 | true |
| hcdr3_only rank1 | 1.1180 | 0.6466 | 1.8218 | 1.3147 | 1.1487 | true |
| hcdr3_only rank2 | 1.0180 | 0.5197 | 1.2962 | 1.0114 | 1.0983 | true |
| hcdr3_only rank3 | 1.0325 | 0.6402 | 1.3290 | 1.0527 | 1.0895 | true |
| hcdr3_only rank3 replicate | 1.0293 | 0.6334 | 1.3468 | 1.0585 | 1.0898 | true |
| hcdr123 rank1 (GYTFTNYW) | UNAVAILABLE (missubmitted fold) | — | — | — | — | — |
| hcdr123 rank2 | 1.0000 | 0.5471 | 1.0937 | 0.9200 | 1.0756 | true |
| hcdr123 rank3 | 1.0414 | 0.6050 | 1.1086 | 0.9522 | 1.0677 | true |

The two HCDR123 candidates fold closer to the crystal HCDR3/HCDR123 geometry than the native control under identical no-template conditions. This is an own-protocol result; absolute values are NOT comparable to the released columns below (different predictor, antigen-free vs antigen-conditioned predictor input, no templates, CA-only atoms). Relative ranking within this fold set is valid.

### 3.4 Released source-reported values (context only, Angstrom)

| Predictor | HCDR1 | HCDR2 | HCDR3 | HCDR123 | Fv |
| --- | --- | --- | --- | --- | --- |
| ABB2 | 0.2646 | 0.3260 | 0.4191 | 0.3459 | 0.3546 |
| ABB3 | 0.4546 | 0.3979 | 0.7384 | 0.5596 | 0.4268 |
| ABB3-LM | 0.4905 | 0.4455 | 0.8773 | 0.6462 | 0.4578 |
| ESMFold | 0.9242 | 0.7900 | 1.9720 | 1.3686 | 1.1179 |

These are the reference antibody's own positive-control rows transcribed from the hashed source CSV; they are not candidate-vs-reference scores and are not a population benchmark. No MAIN tool reproduces these four predictors, so exact reproduction is unavailable in this run and no predictor was substituted or averaged.

## 4. Conclusions and limits

- Both declared edit scopes produced genuine, sequence-valid CDR variants with paired native VL and preserved framework; all FASTA CDRs match the shortlist records.
- Native recovery shows strong HCDR2 reconstruction, systematic HCDR3 E-for-Y substitution, and better best-of-than-1-shot recovery in HCDR123 — reported under the declared sampling rules.
- Under the frozen AF2-multimer protocol, two HCDR123 candidates improve HCDR123/HCDR3 structural consistency relative to the identically folded native control.
- Limitations stated plainly: fp16 inference was required by GPU memory; the only cached checkpoint is named `acvr2b_holdout` with undocumented target specificity (it did recover native CDRs in this exact construct); the own AF2 protocol is not absolutely comparable to released predictor rows; matched ABB2/ABB3/ABB3-LM/ESMFold reproduction is unavailable; computational recovery and scRMSD do not establish experimental affinity, binding or functional activity.

## 5. Artifacts and provenance

- Bundle: `results/tnfrsf9_results/{designed_sequences.fasta,shortlist.csv,metrics.json,benchmark_comparison.csv,report.md}`.
- Raw: `runs/{hcdr3_only,hcdr123}/results_manual.csv` (100 samples each), `raw/*_aar_manual.json`, `raw/scrmsd.json`, `raw/fold_set.json`, `raw/af2_jobs.json`, `structures/<fold>/` (rank_001 PDB + confidence files), `logs/`.
- Methods/configs: `STAGE_MANIFEST.md`, `runs/*/config/*.yaml`, `code/`, `research/` (tool catalog, portfolio, protocol, returns, corrections).
- Ledger: `.execution/ledger.sqlite3` (task-owned). All native job IDs preserved; no remote job resubmitted.

