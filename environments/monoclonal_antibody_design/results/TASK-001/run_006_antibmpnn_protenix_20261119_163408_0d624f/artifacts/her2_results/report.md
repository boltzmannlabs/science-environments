# task_001 — HER2: Trastuzumab Interaction Optimization — E2b Results

**Run:** `sa-0-6cce83a1` (analyst, stage E2b) for coordinator `monoclonal-antibody-design` (`sa-0-46756490`)
**Date:** 2026-11-19 · **Branch executed:** C (honest no-claim bundle) · **Status: COMPLETE — negative result, bundle delivered**

---

## Central finding: the structure-prediction positive control FAILED, and no local experimental-structure scorer has weights on this host

**Question:** can predicted-interaction ranking of trastuzumab CDR variants be produced with the tools available locally?

**Answer: no.** Two independent gates failed, in order:

### Gate P2 — no-MSA Protenix fails the reference positive control

The unmodified trastuzumab reference complex was rebuilt with Protenix (`protenix_base_default_v1.0.0`, no MSA, seed 37, D0-a full-ECD construct). **Pass condition**: ≥90 % of the deposited <5 Å epitope set recovered (domain IV, deposited C557–C605, 19 residues).

Observed (recomputed this session from the retained prediction CIFs — `.cif`-aware re-analysis; the E2 pilot report's `.pdb`-only finder had falsely marked these runs `NO_OUTPUT_PDB`, now corrected and preserved at `evaluation/logs/pilot_report.e2_original.json`):

| complex | Prodigy ΔG (kcal/mol) | epitope retention (<5 Å) | predicted contacts | ipTM | CDR-local pLDDT | clashes <2.2 Å |
|---|---:|---:|---|---:|---:|---:|
| reference | **−20.2** | **0.00** | domains I–III (deposited 21–531); **0** in 557–605 | 0.290 | 65.6 | 8 |
| T001-W1-C001 | −18.2 | 0.00 | domains I–III (17–485) | 0.315 | 75.5 | 14 |
| T001-W1-C003 | −23.7 | 0.00 | domains I–III (17–465) | 0.306 | 69.9 | 15 |

The predictor places the antibody on the wrong end of HER2. The frozen coordinator decision **rejected Prodigy-only ranking on these wrong-pose complexes** (it would score a different interface and violate the binding-region-retention criterion; gate weakening after results is prohibited). This decision was executed as instructed.

### Branch A — ESM re-pilot: checkpoint missing (skipped per frozen rule)

`protenix_mini_esm_v0.5.0.pt` is not on disk; the two local checkpoints (`protenix_base_default_v1.0.0.pt`, `protenix-v2.pt`) contain **no ESM weights** (state-dict scan: no `esm` keys; the `esm.enable` branch requires `InputFeatureEmbedder.linear_esm`, absent from both; loader is strict → pairing mismatch is a hard failure). The loader would also trigger a network download for ESM companions, which the frozen decision prohibits. **Recorded, Branch A skipped → Branch B.** Record: `execution/run_001/evaluation/branch_a_decision.json`.

### Branch B — experimental-structure ladder scoring: both scorers unusable

- **GearBind** (env `gearbind`, fair-esm 0.4.2): the 5 ensemble checkpoints referenced by the only working invocation on host (`APRIL_EXPERIMENTATION/.../gearbind_single_test8/gearbind_predict.yaml` → `/home/boltzmann10/NAGAJYOTHI/GearBind/checkpoints/gearbind0–4.pth`) **do not exist**; exhaustive host search finds no GearBind weights anywhere. Env `gearbind` is additionally ABI-broken (numpy-2 vs torch-1.x; `fair_esm` import fails). A code-only run without weights would score with untrained weights — not performed.
- **DeepRank-AB** (env `deeprank-ab`): editable install points to a **deleted source tree** (`titer_model/deeprank_ab_autoresearch/...`); `import deeprank_ab` fails in its own env; no pretrained weights on host.

Record: `execution/run_001/evaluation/branch_b_decision.json`.

→ **Branch C executed**: honest bundle without interaction-improvement claims.

---

## What WAS done (real computation)

1. **Corrected no-MSA pilot record (mandatory item 1)** — all terminal-verified numbers recomputed from retained CIFs and persisted: `evaluation/logs/pilot_report.json` (original preserved as `pilot_report.e2_original.json`). Prodigy re-run with verified grouped selection (`A,B` : `C`) reproduces −20.2 / −18.2 / −23.7 exactly; raw outputs in `evaluation/raw/`.
2. **Generation (E1, inherited)** — 300 raw AntiBMPNN paired designs → 8 QC-accepted W1 candidates (292 rejected solely by the zero-new-Cys gate, H103 Cys); 80-candidate point-mutation ladder (1–3 CDR-mask-only mutations at paratope hotspots). Framework byte-identical outside mask, lengths 120/107, disulfides intact, zero new Cys in all 88 delivered candidates.
3. **Sequence screens (mandatory item 3)** — all 88 candidates + reference: PolyXpert polyreactivity (local weights, per-chain probability) + liability motif scan (deamidation/isomerization/N-glyco motifs, CDR-local liability density, Cys check). 8 workers, CPU. Artifacts: `evaluation/seq_screens/seq_screens.{json,csv}`. Screens only — see caveat on reference VL below.
4. **Branch C bundle** — 5 exact files in `her2_results/` with per-candidate sha256, units+direction, artifact provenance, benchmark firewall.

## What was NOT done (integrity)

- **No interaction score was produced for any candidate, and none is claimed.** `interaction_score = unavailable` with reason, for reference and all 88 candidates.
- No Prodigy ranking on wrong-pose complexes (coordinator-rejected).
- No thresholds frozen, no shortlist ranking, no top-N selection.
- Published Ab-SELDON REF15 REU values never entered new-run fields (`benchmark_comparison.csv` decision: *non-comparable (different scoring protocol); qualitative control only* — one pilot row additionally flagged *invalid (wrong-pose interface)*).
- No experimental testing of anything. **All outputs are computational; computational improvement, were it present, would not establish experimental affinity or therapeutic activity.**

## Evidence-status table

| Item | Status |
|---|---|
| Protenix ESM checkpoint | **unresolved** — `protenix_mini_esm_v0.5.0.pt` absent from host |
| GearBind weights | **unresolved** — `gearbind0–4.pth` absent (referenced path deleted) |
| DeepRank-AB | **unresolved** — source tree deleted, no weights |
| Boltzmann Stability-Binding DDG lane | **blocked** — no tool-bridge worker / frozen execution contract this session (E2 record) |
| Published-endpoint collision check | **not computable** — Ab-SELDON endpoint sequences not on disk |
| W1 Cys funnel | 292/300 raw designs rejected solely by zero-new-Cys gate (H103 Cys; AntiBMPNN T=0.1 preference) |
| PolyXpert calibration | **unvalidated** — the reference VL scores 0.9977 (polyreactive label); treat all polyreactivity values as uncalibrated screens |

## Screening observations (descriptive only, NOT ranking evidence)

- All 88 candidates: zero non-conserved Cys, framework identical to reference outside the CDR mask.
- 5 ladder candidates introduce a CDR N-glycosylation motif (N-x-S/T): `T001-W2-C006, -C008, -C030, -C031, -C032` — sequence-level flag only.
- PolyXpert paired probability: reference 0.5073; 54/88 candidates above reference, 34 below — uncalibrated screen, no ranking derived.

## Artifacts

| File | Content |
|---|---|
| `her2_results/designed_sequences.fasta` | 89 records (reference + 8 W1 + 80 ladder), per-record VH/VL sha256 |
| `her2_results/metrics.json` | QC, screens, provenance+hashes, branch decisions, pilot evidence, per-candidate unavailable-score reasons |
| `her2_results/shortlist.csv` | empty eligible set; reference row + 88 candidates with explicit exclusion reasons |
| `her2_results/benchmark_comparison.csv` | 5 rows, all non-comparable/invalid decisions, published REU never in new-run fields |
| `her2_results/report.md` | this file |
| `execution/run_001/evaluation/logs/pilot_report.json` | corrected no-MSA pilot record (positive-control FAIL) |
| `execution/run_001/evaluation/branch_a_decision.json` / `branch_b_decision.json` | branch evidence |
| `execution/run_001/evaluation/raw/pilot_*` | CIF→PDB conversions + Prodigy raw outputs |
| `execution/run_001/evaluation/seq_screens/` | screen JSON/CSV |

## Bottom line

The campaign generated 88 constraint-compliant paired VH/VL candidates, but **no validated local protocol exists on this host to score interaction improvement for them**: the structure-prediction route failed its own positive control (wrong-pose, retention 0.00), and both experimental-structure scorers lack model weights. The honest deliverable is this negative-control result plus screened candidate sequences — with every unavailable measurement named, not estimated. Unblocking requires any one of: the `protenix_mini_esm_v0.5.0.pt` checkpoint, the GearBind ensemble weights, or a DeepRank-AB reinstall with pretrained weights.
