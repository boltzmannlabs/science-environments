# Phase 2 Generation Report — task_004 LCAT reference Fab CDR-H3 reconstruction

> **Continuation** of prior dispatch: coordinator run sa-0-5fa742c8 truncated after the masked-input node; this continuation (2026-11-19 UTC) completed the generation nodes. Analyst run for masked-input node: sa-0-0225c07f. Scope remains GENERATION ONLY — no evaluation against native CDR-H3 anywhere in this phase; the native CDR-H3 sequence was never recorded in any artifact.

## 1. Masked design input (produced in prior dispatch — unchanged)

| Item | Value |
|---|---|
| Source (Phase-1, byte-verified) | `research/sources/dataset_5bv7.pdb` |
| Source sha256 | `bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783` (matches Phase-1 declared hash) |
| Masked input | `runs/masked_input/masked_5bv7_cdrh3_masked.pdb` |
| Masked input sha256 | `cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1` |
| Mask format | **coordinates-removed**: ALL ATOM/HETATM rows for chain C residues with IMGT position 105–117 (including insertion codes) deleted; every other byte unchanged |
| Mask positions (tokens only) | 105, 106, 107, 108, 109, 110, 111, 111A, 111B, 111C, 112, 112A, 112B, 112C, 113, 114, 115, 116, 117 |
| Residues removed (count) | 19 position tokens (155 ATOM rows) |
| Insertion codes found | 111A, 111B, 111C, 112A, 112B, 112C |
| Gate record | `runs/masked_input/masked_input_gate.json` |

All gate checks passed in the prior dispatch (source hash, chain presence, L4F/N5D preservation, exact-row removal, post-mask emptiness, chain mapping vs rabd_test.json, byte-identity elsewhere); re-verified by the Phase-2 reviewer audit (§7). FREEZE DISCIPLINE honored: only position tokens and counts appear in artifacts; no native CDR-H3 sequence text.

## 2. wf1_n2 — prior-run re-verification gate (this continuation)

All three populations of `/home/boltzmann10/lcat_task004/run_5bv7_abflow` verified (integrity, counts, seed records, pose-blind discipline). Evidence: `runs/wf1_abflow/prior_run_reuse_decision.json`.

| Population | n | Seed | Verification | Decision |
|---|---|---|---|---|
| one_shot | 1 | 2023 | integrity OK (1/1 parse, hashes match freeze), seed record present, pose-blind by construction | **REUSE** |
| abflow_g30 | 32 | 20261114 | pose-blind **conclusive at code+config level** (see below) | **REUSE** |
| multi_cdr_1shot | 1 | 2023 (recorded; assignment declares none for this track) | six-CDR conditioning — separate declared track, not H3-only | **REUSE** (kept separate; H3 window used for cross-population dedup only, never merged into H3-only metrics) |
| gen_g30_prev | — | — | excluded by assignment; never read or imported | **EXCLUDED** |

abflow_g30 pose-blind evidence: input JSON has no `cdrh3_seq` key (all 32 replicate lines verified); cmask = full antibody with native pose withheld (init_interface noise init); smask = H3-only; paratope sequence torch.randint noise-init with per-step overwrite; pmets ranking frozen before native scoring. **Caveat:** conditioned on the prior run's own masked entry built from the original 5bv7.pdb (`bfaa5a0e…`), not the campaign masked artifact (`cd5ddffc…`) — sampler-level masking means no native-H3 leak into generation.

## 3. Lane-by-lane generation outcomes

| Lane | Workflow | Status | Outcome detail |
|---|---|---|---|
| wf1 | AbFlow (prior-run reuse) | **completed_via_reuse** | 34 raw / 5 unique (4 duplicate groups sizes 18/6/5/4 + 1 singleton). Freeze: `runs/wf1_abflow/candidates_freeze.json`. Candidates: `runs/wf1_abflow/candidates/{one_shot,abflow_g30,multi_cdr_1shot}/`. No fresh sampling. |
| wf2 | DiffAb local | **completed** | torch 1.12.1+cu113 native on RTX 3090 (fp32; bf16 not used by upstream torch 1.12) per `runs/wf2_diffab/env_resolution.md`. input_format_consumed=backbone_retained (DiffAb in-context conditioning on intact backbone; campaign masked input recorded, lane adapter used backbone per method contract). 16 raw / 16 unique. Freeze: `runs/wf2_diffab/candidates_freeze.json`. Generation from background run adopted after reconciliation (complete 16/16 sampling, exit 0). |
| wf3 | AntiBMPNN | **completed** | Completion adapter adopted wf2 candidate 0000.pdb scaffold (sha256 `b3ae739d66919adda381fb462ada6a473e6a87417a20d7b107382433aae709cb`). Local antibmpnn_020, temp 0.1, seed 37, batch 1, 8 samples. 8 raw / 8 unique. Freeze: `runs/wf3_antibmpnn/candidates_freeze.json`. |
| wf4 | Boltzmann agcdr_diff | **blocked_pre_submission** | ZERO submissions (two gate refusals across runs sa-1-1aeba64c and sa-0-3ad1cb76): structured frozen assignment carries `max_submissions={}` and `tool_arguments={}` so the connector execution gate refuses boltzmann_submit. Prepared byte-verified inputs + exact contract to freeze: `runs/wf4_agcdr_diff/{blocker.md,module_contract_extract.json,input_antibody_BC.pdb,input_antigen_A.pdb}`. Requires MAIN/parent to freeze `tool_arguments.boltzmann_submit` experiment_data + `max_submissions {agcdr_diff: 1}` before any submission. |
| wf5 | IgDesign | **blocked_gate_not_confirmed / descoped** | Gate check `runs/wf5_igdesign/gate_check.md`: IgDesign requires complete per-chain coordinates (nan_to_ca repairs only within-residue atoms; pdb_antibody.py:288-290 positional alignment); coordinates-removed H3 cannot serve as conditioning; H3 masking would need the tool's fixed CDR windows on an intact PDB. |
| wf6 | ToolUniverse | **feasibility_only** | Installed in dedicated venv, no credentials (.env absent) → keyless read-only registry only; no generation capability this task. Findings: `runs/wf6_tooluniverse/registry_findings.md`. |

## 4. Freeze manifests

| Manifest / gate record | Path |
|---|---|
| wf1 reuse freeze | `runs/wf1_abflow/candidates_freeze.json` |
| wf2 generation freeze | `runs/wf2_diffab/candidates_freeze.json` |
| wf3 generation freeze | `runs/wf3_antibmpnn/candidates_freeze.json` |
| Masked-input gate record | `runs/masked_input/masked_input_gate.json` |

All manifest sha256 entries re-verified against disk by the reviewer audit (§7).

## 5. Remote job IDs

**NONE** — zero Boltzmann submissions campaign-wide in Phase 2; nothing to reconcile.

## 6. Reviewer audit

`runs/phase2_review/audit_findings.md` (reviewer run sa-1-e35e84aa): all executed lanes consistent; native-H3 text leakage scan clean (0 hits / 79 files); no `lcat_results/` writes home-wide (0 matches).

## 7. Blockers

1. **wf4 contract-freeze gap (requires parent action):** the structured `delegate_task.assignment` still carries empty `tool_arguments`/`max_submissions`; MAIN/parent must freeze `tool_arguments.boltzmann_submit` (agcdr_diff experiment_data) and `max_submissions {agcdr_diff: 1}` before any submission. Inputs remain byte-frozen and verified on disk.
2. **wf5 gate not confirmed:** IgDesign conditioning contract incompatible with coordinates-removed H3 masking (descoped; see §3).

## 8. Child run IDs

| Run ID | Role |
|---|---|
| sa-0-0225c07f | masked-input (prior dispatch) |
| sa-0-1d5094e3 | wf1_n2 gate |
| sa-1-1aeba64c | wf4 attempt-1 blocked |
| sa-0-05166e8d | wf1 reuse+freeze |
| sa-1-c1905b3e | wf2 generation (truncated mid-run, work completed on disk) |
| sa-2-dbd68e48 | wf6/wf5 evidence gathering (truncated, evidence gathered) |
| sa-0-3ad1cb76 | wf4 attempt-2 blocked |
| sa-1-8594c911 | wf2 reconciliation+freeze |
| sa-2-5d16fa66 | wf6+wf5-gate completion |
| sa-0-71735a51 | wf3 discovery (truncated) |
| sa-0-10b956bc | wf3 completion |
| sa-1-e35e84aa | reviewer audit |

## 9. Totals

Raw candidates 34+16+8 = **58**; unique 5+16+8 = **29**, across three executed generation lanes (wf1 reuse, wf2 local, wf3 local).

## 10. Protected paths

- `lcat_results/` — does not exist / untouched (verified home-wide by reviewer audit; no writes made).
- Native CDR-H3 sequence: never recorded in any Phase-2 artifact (leakage scan 0/79 files).
