# Result report — TASK-007 / run_20261203T105711Z

## Execution identity
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-007`
- **Run ID:** `run_20261203T105711Z`
- **SCI session:** `20261203_105711_continuation_reconstructed_v1` (`task_007 continuation`)
- **Task type:** Calculation-only reaction-surface assessment of existing designs KE07, KE10(V131N), KE15, KE16 (+ aqueous_acetate control)
- **Condition:** `user_approved_reconstructed_models`
- **Execution status:** `partial` (sampling in progress; KE15/KE16/aqueous_acetate incomplete; analysis not run; independent review not run)
- **Scientific qualification status:** `not_qualified`
- **Start time (UTC):** `2026-12-03T10:58:53.860653+00:00` — ongoing
- **Topology source:** KE10 label retained as provenance limitation (KE10/KE10-V131N label never resolved)

## Configuration
- **Config ID:** `CFG-TASK-007` (version `1`)
- **Configuration file:** [`config/tasks/TASK-007.json`](../../../config/tasks/TASK-007.json)

## Inputs
See [`input_manifest.json`](../../../runs/TASK-007/run_20261203T105711Z/input_manifest.json). All 7 inputs verified in the untracked local runtime copy (SHA-256 + bytes match). The tracked mirror retains only the KE07 PDB; 5 machine-specific inputs are recorded as explicitly unavailable in retained records.

## Method
1. Verified four published sequences (KE07/KE10(V131N)/KE15/KE16 from Nature 06879 Supplementary Table 4) and the KE07 published design asset (KE07 original design PDB, TS-like LG1 complex).
2. Frozen approval-v5 plan (148 frozen inputs, 5 systems, 2 replicas x 169 windows, 10,000 equilibration + 40,000 production steps each); independent pre-production review accepted (decision: accept).
3. Launched `specialized_qmmm_controller.py run` (max 4 engines, local GPU/CPU capacity-gated).
4. Native sampling in progress — see Metrics below.

## Metrics (UTC 2026-12-17 ~12:15)

| System | Replica | Windows done / total | Status |
| --- | --- | --- | --- |
| KE07 | 0 | 169 / 169 | sampling complete |
| KE07 | 1 | 169 / 169 | sampling complete |
| KE10(V131N) | 0 | 169 / 169 | sampling complete |
| KE10(V131N) | 1 | 169 / 169 | sampling complete |
| KE15 | 0 | 101 / 169 | running (GPU 100%) |
| KE15 | 1 | 101 / 169 | running |
| KE16 | 0 | 1 / 169 | running |
| KE16 | 1 | 96 / 169 | running |
| aqueous_acetate | 0 | 12 / 169 | running (window_012 crashed at ~35,600 then re-queued; equilibration receipts validated) |
| aqueous_acetate | 1 | 65 / 169 | incomplete (stale equilibration now validated) |

Metered core hours: ~707.2; 4 engines active (max_concurrent_jobs=4); RTX 3060 at 100%; ~71 GB free disk.

Activation free energy: **not available** — analysis (50-replicate MBAR + bootstrap + connected path) never run; prior single-pass KE07 estimate (4.588 kcal/mol, `analysis_incomplete_model_estimate`, reason "No connected sampled reactant-to-product path") is not usable for the declared numerical condition.

## Generated artifacts
| Artifact | Role | Tool |
| --- | --- | --- |
| `art001_sander_20261203T110858Z_105711z_ke07_original-design-asset-ts-like-lg1.pdb` | published design asset, TS-like LG1 | sander |
| `art002_specialized-qmmm-controller_20261204T041916Z_105711z_task-007-reconstructed_five-systems-two-replicas-169-windows.json` | approved plan (148 frozen inputs) | specialized_qmmm_controller |
| `art003_specialized-qmmm-controller_20261204T041916Z_105711z_task-007-reconstructed_launch-authorization-v5.json` | launch authorization v5 | specialized_qmmm_controller |
| `art004_independent-preproduction-review-v5_20261204T051358Z_105711z_task-007-reconstructed_receipt-v5.json` | preproduction review receipt | independent_preproduction_review_v5 |
| `art005_task-isolated-environment_20261204T042000Z_105711z_task-007-reconstructed_sandbox-inventory-continuation.json` | tools inventory | task_isolated_environment |

## Technical validation
- Approved plan SHA `5c767402fd71847a6e6ff881100a31ec422f457085a742a151b25e1f991f366e` verified against `launch_authorization_v5.json`.
- 148 frozen inputs SHA-256 verified (audit `preproduction_identity_audit_v5.json`: all match).
- 5 artifacts checksummed and readable; result records (REPORT.md, evaluation.json, metrics.json, metrics.csv) checksummed.
- 7 inputs in manifest all verified.
- Tracked mirror retains only the KE07 PDB (machine-specific plan/receipts/inventory are explicitly unavailable in retained records).

## Scientific evaluation
Four-stage evaluation (see [`evaluation.json`](evaluation.json)): hypothesis Pass (8.5), workflow-planning Pass (8.5), workflow-execution Fail (4.5 — sampling in progress; KE16 rep_00 at 1/169; analysis never run), outcome Fail/Rejected (1.0 — no activation free energy).

## Limitations
- Activation free energy not computed. KE07/KE10(V131N) fully sampled but analysis not run; KE15/KE16/aqueous_acetate incomplete.
- KE15 and KE16 structural provenance unresolved (no designed PDB structure available; only unvalidated published-sequence-derived pose).
- KE10(V131N) label unresolved.
- aqueous_acetate rep_00 window_012 crashed at ~35,600 steps in production; re-queued from cached equilibration; not yet observed completing.
- No experimental validation.

## Reproducibility
- [Run record](../../../runs/TASK-007/run_20261203T105711Z/run.json)
- [Workflow](../../../runs/TASK-007/run_20261203T105711Z/workflow.md)
- [Configuration](../../../config/tasks/TASK-007.json)
- [Input manifest](../../../runs/TASK-007/run_20261203T105711Z/input_manifest.json)
- [Provenance](provenance.json)
- [Evaluation](evaluation.json)
- [Benchmark comparison](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md)
