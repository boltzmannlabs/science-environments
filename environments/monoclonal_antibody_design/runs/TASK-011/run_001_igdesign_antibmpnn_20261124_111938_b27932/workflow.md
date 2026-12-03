# IL-17A Afasevikumab IgDesign CDR redesign — run report

**Task:** `TASK-011`
**Run:** `run_001_igdesign_antibmpnn_20261124_111938_b27932` (session 20261124_111938_b27932)
**Status:** computational execution complete; independent review pending

## Objective and reference

Reference-backbone-conditioned heavy-chain CDR redesign of Afasevikumab (anti-IL-17A/F, MCAF5352A) preserving the framework and paired VL, with the two edit scopes kept separately labelled (HCDR3-only; HCDR123). The released `Afasevikumab-IL17A.csv` (SHA-256 `71aeb844…dd44`) supplies the positive-control CDRs HCDR1 `GFTFDDYA` (VH 26–33), HCDR2 `INWSSGGI` (51–58), HCDR3 `ARDIGGFGEFYWNFGL` (97–112, 16 aa).

**Reference structure.** PDB 6PPG is the only deposited Afasevikumab complex (X-ray 2.75 Å). Its antigen is the IL-17FF homodimer (chains F,G); no IL-17A complex is deposited. Chain F is the functional antigen (198/209 heavy-atom contacts <5 Å to VH/VL; chain G makes only crystal-packing contacts) and was used as the antigen conditioning chain. The CSV VH/VL are exact 1-based prefixes of 6PPG chains H/L.

## Workflows executed (5, distinct hypotheses)

| Run | Method | Scale | Receipt |
| --- | --- | --- | --- |
| wf1 | IgDesign HCDR3-only masked native reconstruction (rev 70431eef, local fp16 wrapper, GPU-lock serialized) | 1-shot + 100 samples | logs/igdesign_hcdr3_*.log |
| wf2 | IgDesign HCDR123 masked native reconstruction | 1-shot + 100 samples | logs/igdesign_hcdr123_*.log |
| wf3 | AntiBMPNN HCDR3-only fixed-backbone redesign (antibmpnn_020, remote) | 40 sequences | doc 6b05a35db5e9e7e2abe1d025 |
| wf4 | AntiBMPNN HCDR123 redesign | 40 sequences | doc 6b05a36d7fb17f3eac9cb5b6 |
| wf5 | Boltz2 Fv structural-consistency evaluation, 12-candidate panel + native control | 13 models | results/raw/boltz2_job_map.json |

Parallelism: AntiBMPNN remote submissions ran while local IgDesign GPU stages held the exclusive lock; Boltz2 evaluation ran after the panel was fixed.

## Native-sequence recovery (higher is better)

| Scope | Rule | HCDR1 | HCDR2 | HCDR3 |
| --- | --- | --- | --- | --- |
| HCDR3-only | 1-shot | — | — | 0.5000 |
| HCDR3-only | max over 100 | — | — | 0.6875 |
| HCDR123 | 1-shot | 0.7500 | 0.7500 | 0.4375 |
| HCDR123 | per-CDR max over 100 | 0.8750 | 1.0000 | 0.6875 |

Pool means: HCDR3-only 0.518; HCDR123 HCDR1 0.780 / HCDR2 0.840 / HCDR3 0.518. The 100-sample rows report each CDR's own maximum and need not belong to one sequence. The native sequence was held only in the evaluator, never in the generation config.

## Structural consistency (Å, lower is better; Boltz2 vs experimental 6PPG Fv)

Protocol: backbone N/CA/C/O; one Kabsch fit on VH+VL framework (excluding HCDR1/2/3 and VL 24–34/50–56/89–97); each region scored in that frame. Sequence identity of every model to its submitted VH/VL was verified before scoring.

| Rank | Candidate | HCDR3 | HCDR123 | Fv | VH pLDDT |
| --- | --- | --- | --- | --- | --- |
| — | native control | 0.4902 | 0.4468 | 0.6316 | 97.74 |
| 1 | igdesign_hcdr3_top1 | 1.5868 | 1.2511 | 0.8161 | 94.60 |
| 2 | igdesign_hcdr123_top3 | 1.4138 | 1.1518 | 0.8249 | 95.38 |
| 3 | antibmpnn_hcdr3_top2 | 1.5973 | 1.3076 | 0.9482 | 95.80 |
| 4 | antibmpnn_hcdr123_top1 | 1.9156 | 1.4925 | 0.9745 | 95.55 |
| 5 | igdesign_hcdr3_top3 | 2.2749 | 1.6688 | 0.9787 | 94.78 |
| 6 | igdesign_hcdr123_top2 | 2.0669 | 1.7190 | 0.9796 | 95.16 |
| 7 | igdesign_hcdr123_top1 | 2.2861 | 1.7174 | 0.9801 | 95.11 |
| 8 | igdesign_hcdr3_top2 | 2.4472 | 1.8609 | 1.0408 | 96.97 |

Remaining four candidates span Fv 1.05–1.48 Å (see metrics.csv). All 13 models predicted with high confidence (VH pLDDT 94.6–97.7).

## Benchmark comparison

Executed native-control scRMSD (Boltz2 protocol) vs released CSV positive-control rows: 0.38/0.42/0.49/0.45/0.63 Å (H1/H2/H3/H123/Fv) against ABB2 0.414/0.454/0.504/0.471/0.411, ABB3 0.457/0.397/1.567/1.149/0.710, ABB3-LM 0.539/0.472/1.132/0.877/0.676, ESMFold 1.024/2.609/3.616/2.916/1.558. These use different predictors and protocols; they are reference context, not a head-to-head method comparison. Full table: benchmark_comparison.csv (41 rows).

## Interpretation

- All 12 designs preserve the native VL and VH framework exactly (mask-verified after generation); edits fall strictly inside the declared scopes.
- IgDesign reconstructs HCDR1/2 better than HCDR3 (best-of-100 AAR 0.875/1.000 vs 0.6875); the 16-residue HCDR3 remains hardest, consistent with the family pattern in task_015.
- Every candidate has larger Fv deviation than the same-protocol native control (0.82–1.48 Å vs 0.63 Å). The best whole-Fv candidate is `igdesign_hcdr3_top1` (0.816 Å); the lowest HCDR3 deviation is `igdesign_hcdr123_top3` (1.414 Å).
- High predicted confidence does not imply native recovery or improved binding. No affinity or activity was measured.

## Execution incidents (retained evidence)

1. Two Boltz2 submissions with hand-typed payloads were excluded before analysis (transcription errors: one corrupted CDR3, one duplicated native payload); a third submission failed service-side (empty PDB) and was replaced by a linked resubmission. All excluded/valid job IDs are recorded in results/raw/boltz2_job_map.json.
2. An early local Kabsch implementation error (transposed rotation) inflated all scRMSDs ~20x; it was caught by the native-control sanity check, corrected, and all 13 members re-scored. The corrected native control (0.63 Å) is consistent with the family protocol's scale.

## Files

- results/: candidates.csv, shortlist.csv, sequences.fasta, metrics.csv, metrics.json, benchmark_comparison.csv, structures/ (13 PDBs), raw/ (generation CSVs, AAR JSONs, panel, job maps, metrics)
- code/: run_igdesign.py, stage scripts, compute_aar.py, build_panel.py, analyze_boltz2.py, write_benchmark_comparison.py, configs
- inputs/: Afasevikumab-IL17A.csv, 6ppg.pdb, complex_hlf_6ppg.pdb, masks.json, native_cdrs.json
- .execution/: ledger.sqlite3, plan.json, remote_jobs.json

Computational recovery and scRMSD do not establish experimental affinity or functional activity.
