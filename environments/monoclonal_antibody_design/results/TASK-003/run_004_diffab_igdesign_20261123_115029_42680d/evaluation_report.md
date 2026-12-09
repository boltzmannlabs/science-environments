# Evaluation report — TASK-003 / run_004_diffab_igdesign_20261123_115029_42680d

- **Task ID:** `TASK-003` (`task_003_pd1_framework_guided_cdr_design`)
- **Run ID:** `run_004_diffab_igdesign_20261123_115029_42680d`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | Pre-registered deliverable, matched comparators, pre-decided ipTM and overlap metrics |
| `workflow_planning` | 1 | Correct | 9.0 | Frozen deterministic selection with timestamp, input hashes, review hierarchy |
| `workflow_execution` | 1 | Successful | 8.0 | Gates, screening, refinement, review ran; back-filled receipt disclosures |
| `outcome` | 1 | Accepted | 8.5 | Review accept_with_notes, 27 findings resolved; discordance preserved not averaged |

## Run context

**Record 4**  Matched method comparison · normal agent.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Pre-registered deliverable, matched comparators, pre-decided ipTM and overlap metrics

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-003/reference.md), [workflow record](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

DiffAb structure-plus-sequence codesign or IgDesign antigen-conditioned LM redesign was expected to give better PD-1 CDR-H3/L3 candidates on the frozen humanized framework under a matched evaluation.

The hypothesis was that two mechanistically distinct generators, DiffAb codesign_multicdrs (SE(3) diffusion of structure and sequence) and IgDesign ESM-2 3B LMDesign (antigen-conditioned language-model redesign), run on the identical byte-protected IGHV3-23*01+IGHJ4*02/IGKV1-5*01+IGKJ1*01 framework in complex with PD-1 ECD Q15116 mature 25-150 (UniProt-canonical C93), would differ in Protenix-predicted ipTM and overlap with the 26-residue 4ZQK PD-L1 footprint. The matched comparators were the published H965 design and the D12 (8AS0) sequence scored in the same stack; the expected deliverable was a pre-registered shortlist, metrics, benchmark comparison and a two-predictor concordance record.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Frozen deterministic selection with timestamp, input hashes, review hierarchy

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d.json), [workflow record](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/workflow.md), [input manifest](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/input_manifest.json), [run code (`anarci_calls.py`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/anarci_calls.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was a two-arm matched stack: sequence gates, Protenix screening, frozen selection, Protenix refinement and a Boltz-2 concordance check.

Arm A ran DiffAb codesign_multicdrs.pt on CDR-H3 plus CDR-L3 with seed 20261123 (32 raw, 32 unique); arm B ran IgDesign ESM-2 3B LMDesign fp16 with seeds 2000-2031 (32 raw, 30 unique after 2 duplicates). Inputs were copied byte-identical from the verified stage-0 (stage0_sequences.fasta aa5b18a9, stage0_complex.pdb acf76ca9). The stack applied sequence/framework gates E01-E04, Protenix sequence-only rediffusion screening (seed 101 x 5), interface metrics (26-residue footprint overlap, paratope, contacts, CDR pLDDT), a pre-registered deterministic selection frozen 2026-11-23T18:54:26Z (best screening ipTM, then overlap, then fewer liability flags, then larger min(H965, D12) CDR-H3 distance; size 10, cap 4 per arm), Protenix refinement (seeds 101/102/103 x 5) and Boltz-2 concordance (seed 37, 1 sample) never averaged with Protenix. The review ran through the named hierarchy sa-0-5d45d2fb to sa-0-bcd232b4 to leaf sa-0-0a38959b.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Gates, screening, refinement, review ran; back-filled receipt disclosures

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/logs/execution_summary.md), [run code (`anarci_calls.py`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/anarci_calls.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

DiffAb and IgDesign produced 62 unique candidates, 55 passed the gates with 7 DiffAb N-glycosylation failures, and 48 records were evaluated with 33/46 candidates above the matched H965 ipTM.

Generation gave 32 DiffAb and 32 IgDesign raw samples, 62 unique paired candidates with framework byte-exact on 64/64 records; the gate passed 55 and failed 7, all DiffAb designs carrying an N-glycosylation NX(S/T) motif in a CDR. The evaluated pool was 48 records (46 candidates by lane-balanced cap plus H965 and D12). Screening medians were DiffAb ipTM 0.6357 (range 0.5684-0.8073, n=21) and IgDesign 0.7046 (0.6523-0.8221, n=25); epitope-overlap medians 0.1154 and 0.1923; CDR-H3/L3 pLDDT medians 85.11 and 81.63. H965 scored 0.6501 ipTM, 0.0769 overlap, 90.25 CDR pLDDT and Boltz-2 0.7502; D12 scored 0.6154, 0.0385, 86.62 and 0.8512. 33/46 candidates exceeded H965 ipTM and 43/46 exceeded D12. The strict-cap shortlist held 8 members (4 per arm) led by W2_006 at 0.8221; refinement ran 10/10 x 15 poses with 7/8 above H965 best-of-15 (w3_diffab_010 at 0.6500 below, corrected per review). Process disclosures included back-filled receipts for direct MAIN launches, the S1 invalidate-to-v2 chain after the frozen E5 collector annotated the shortlist, and the E5 reporting-count fix.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Review accept_with_notes, 27 findings resolved; discordance preserved not averaged

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

IgDesign led DiffAb on median ipTM (0.7046 vs 0.6357), 33/46 candidates exceeded the matched H965 (0.6501), and Boltz-2 concordance was discordant at 12/28 global and 14/28 pair sign agreement.

The shortlist leader W2_006 reached Protenix ipTM 0.8221, overlap 0.1923, CDR pLDDT 86.26 and Boltz-2 ipTM 0.652; the best DiffAb member w3_diffab_025 reached 0.8073 with CDR pLDDT 94.96 but one liability flag. Boltz-2 versus Protenix global ipTM sign agreement was 12/28 (0.4286) and antibody-antigen pair agreement 14/28 (0.5), with Boltz-2 reordering the comparators (H965 0.7502 below D12 0.8512); the disagreement was preserved, not averaged. The independent result review returned accept_with_notes with all 27 findings resolved, and the ledger reached check-complete true after a runtime repair to the folder-deliverable gate (plan_sha256 c3066caa, results_sha256 0d8eb951). Not established: affinity, PD-1/PD-L1 blockade or function (all scores computational), the published panel AUROC 0.76, EF1% 7.41, campaign AUC 0.95 and CDR-H3 AAR 0.317 (source_reported only, counterparts not_evaluated), a fresh CA-under-10-A recomputation of the 26-residue mask, and multi-seed screening scope beyond seed 101 x 5.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-003/reference.md)
- [Run configuration](../../../config/tasks/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d.json)
- [Workflow record](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/logs/execution_summary.md)
- [Run code (`anarci_calls.py`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/anarci_calls.py)
- [Run code (`bz_collect.py`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/bz_collect.py)
- [Run code (`bz_prep.py`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/bz_prep.py)
- [Run code (`c1_run.sh`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/c1_run.sh)
- [Run code (`d1_run.sh`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/d1_run.sh)
- [Run code (`d2_run.sh`)](../../../runs/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/code/d2_run.sh)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/specialist_vs_reference.md)
