# Task 012 — ACVR2B reference-conditioned CDR redesign of Bimagrumab

**Task:** `task_012_acvr2b_igdesign_cdr_redesign` · **Run:** `run_001` · **Status:** completed
**Target:** human ACVR2B (Q13705) ligand-binding domain, PDB 5NGV complex with Bimagrumab (BYM338) Fv
**Reference:** released `Bimagrumab-ACVR2B.csv` (sha256 `5775fdfa…cae9`, byte-identical to the benchmark-declared hash)

## 1. Verified inputs and identity

- 5NGV chains: **H** = VH 113 aa (resnum 2–114), **L** = VLκ 111 aa (2–112), **A** = ACVR2B ECD 93 aa (25–117); ACVR2B identity 93/93 vs Q13705 DBREF 24–117.
- Native CDRs (CSV ↔ structure cross-verified, unique in-chain): HCDR1 `GYTFTSSY` (0-based 24–31), HCDR2 `INPVSGST` (49–56), HCDR3 `ARGGWFDY` (95–102).
- AntiBMPNN mask semantics resolved by a 3-sample probe (job `6b05b5b61715676d0340605a`): `residue_positions_to_design` is **1-based chain-sequence index** → HCDR3 `96-103`, HCDR123 `25-32,50-57,96-103`; verified via the backend's fixed-position map and observed edit positions.

## 2. Executed workflows (4 cells, parallel where feasible)

| Cell | Generator | Scope | Samples | Control/mask evidence |
|---|---|---|---|---|
| WF-A | IgDesign local (rev 70431eef, ACVR2B-holdout ckpts `7aa89778…`/`5ead311d…`) | HCDR3-only | 1 + 100 (seed 0, knobs 10×10×1) | all edits inside mask; VL conditioned, not predicted |
| WF-B | IgDesign local | HCDR123 | 1 + 100 | same |
| WF-C | AntiBMPNN (Boltzmann, `antibmpnn_020`) | HCDR3-only | 1 + 100 (backend seed 37, T 0.1) | 100/100 mask-conformant; L+A fixed |
| WF-D | AntiBMPNN | HCDR123 | 1 + 100 | 100/100 mask-conformant |

Local GPU stages ran under the shared exclusive GPU lock via the runtime scheduler; AntiBMPNN/Boltz2 ran remotely in parallel.

## 3. Sequence validity and native recovery (computed)

All 402 samples passed VL/framework/length integrity (VL byte-exact — AntiBMPNN's returned CSV `light_chain` column drops one terminal W, a documented backend parser artifact; chain L was fully **fixed** in its fixed-position map, and the model-output FASTA carries only chain H).

| Endpoint (aggregate = matches/24 or /8 for HCDR3-only) | IgDesign HCDR3 | IgDesign HCDR123 | AntiBMPNN HCDR3 | AntiBMPNN HCDR123 |
|---|---|---|---|---|
| 1-shot HCDR3 AAR | **0.875** | 0.875 | 0.750 | 0.750 |
| Best-of-100 oracle HCDR3 AAR | **0.875** | 0.875 | 0.875 | 0.750 |
| Best-of-100 model-score HCDR3 AAR | 0.750 | 0.750 | 0.750 | 0.750 |
| 100-pool mean aggregate AAR | 0.750 | **0.783** | 0.696 | 0.747 |
| Distinct CDR tuples / 100 | 44 | **88** | 6 | 37 |

Sampling-temperature note: AntiBMPNN's backend-fixed T=0.1 concentrates samples (only 6 distinct HCDR3s); IgDesign's 0.5 pipeline yields far higher diversity. These are computational recovery metrics under a masked native-reconstruction framing — low recovery is not failure for redesign.

## 4. Structural consistency (Boltz2, Fv-only, 3 replicates each)

Native positive control (unmodified Bimagrumab Fv through the identical evaluator): Fv scRMSD **0.264 ± 0.009 Å** (per-replicate 0.256/0.274/0.263) — passes the pre-declared 2.25 Å tripwire by ~8×.

| Candidate (shortlist) | HCDR3 | Fv scRMSD (mean ± sd, Å) | ΔFv vs native control |
|---|---|---|---|
| IgDesign_hcdr3_only_002 | ARGGDFDY | **0.231 ± 0.029** | −0.033 |
| AntiBMPNN_hcdr3_only_048 | ARGGVMDY | 0.290 ± 0.041 | +0.026 |
| AntiBMPNN_hcdr123_087 | ARGGVMDY | 0.286 ± 0.019 | +0.022 |
| IgDesign_hcdr3_only_003 | ARGSEFDY | 0.289 ± 0.014 | +0.025 |
| AntiBMPNN_hcdr3_only_050 | ARGGALDY | 0.290 ± 0.020 | +0.026 |
| IgDesign_hcdr3_only_001 | ARGSDFDY | 0.326 ± 0.056 | +0.062 |
| AntiBMPNN_hcdr3_only_049 | ARGGVFDY | 0.332 ± 0.052 | +0.068 |
| AntiBMPNN_hcdr123_086 | ARGGAMDY | 0.380 ± 0.076 | +0.116 |
| AntiBMPNN_hcdr123_085 | ARGYAMDY | 0.508 ± 0.106 | +0.244 |

Every redesigned candidate remains within ~0.24 Å of the native control's Fv self-consistency on the fixed backbone; the best (IgDesign_002) is statistically indistinguishable from the native control.

**Comparability:** released ABB2/ABB3/ABB3-LM/ESMFold scRMSD values (positive control: Fv 0.435/0.724/0.921/1.124 Å) remain `source_reported` context — those predictors were not re-executed, so no cross-predictor numeric comparison is valid. Only within-Boltz2 design-vs-native-control deltas are interpreted.

## 5. Ranking and shortlist

Ranking rule (pre-declared, metric-agnostic): generator model score (IgDesign: min summed ce_loss; AntiBMPNN: max score), top-3 non-duplicate per cell; scRMSD never used for selection. 87 distinct candidates → 12 shortlisted (shortlist.csv with changes-from-reference, scRMSD and deltas). All pair with the unmodified VL; framework untouched.

## 6. Benchmark comparison summary

`benchmark_comparison.csv` carries 108 rows: released positive-control scRMSD (20, source_reported), released IF-row AAR aggregates (6, dataset scope), executed AAR endpoints (36), executed Boltz2 scRMSD (45 + control), each labelled with measurement class, scope, sampling rule and units. Executed-vs-released comparisons are qualitative only.

## 7. Limitations

- Computational recovery/scRMSD only; no affinity, function or experimental claim (released KD column excluded — unit conflict vs published pM values).
- AntiBMPNN seed/temperature are backend-fixed (37/0.1); payload hashes + job IDs recorded instead (C6 partial).
- ACVR2B-holdout checkpoint split provenance (was 5NGV/Bimagrumab excluded from fine-tuning?) unverified at rev 70431eef — AAR magnitudes are conditional on it.
- Boltz2 exposes no seed field; replicate submissions (3×) serve as seed replicates.

## 8. Artifacts

`acvr2b_results/`: designed_sequences.fasta (175 VH/VL records + reference), shortlist.csv (12), metrics.json, benchmark_comparison.csv, report.md (this file), raw/ (generation CSVs + pkls, AntiBMPNN archives, 27 Boltz2 predictions + manifests). Env-tree packaging: `configs/`, `src/`, `results/` under the environment repo mirror this run. Execution ledger: `.execution/ledger.sqlite3` (frozen plan sha `16bb2890…`, all stages validated).
