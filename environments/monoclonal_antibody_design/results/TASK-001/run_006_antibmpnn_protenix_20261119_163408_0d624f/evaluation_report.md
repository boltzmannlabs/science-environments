# Evaluation report — TASK-001 / run_006_antibmpnn_protenix_20261119_163408_0d624f

- **Task ID:** `TASK-001` (`task_001_her2_trastuzumab_interaction_optimization`)
- **Run ID:** `run_006_antibmpnn_protenix_20261119_163408_0d624f`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | pre-decided 90% epitope-recovery qualification threshold |
| `workflow_planning` | 1 | Correct | 9.0 | reviewer-confirmed gates and pre-specified honest no-claim fallback |
| `workflow_execution` | 1 | Successful | 8.5 | failed routes stopped honestly; fallback bundle sha256-verified |
| `outcome` | 1 | Accepted | 7.5 | verified negative control with stated reason and unblocking routes |

## Run context

**Record 6**  Partial scientific run · specialist.
**Verified session**  `task1_1_subagent` · `20261119_163408_0d624f`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** pre-decided 90% epitope-recovery qualification threshold

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md), [benchmark definition](../../../benchmark/definitions/TASK-001/reference.md), [workflow record](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Can the available predictor support a valid candidate ranking after the reference qualifies?

The specialist's working idea was that AntiBMPNN paired designs on the 1N8Z framework could be ranked for HER2 interaction if the structure predictor first passed a positive control: rebuild the unmodified trastuzumab–HER2 complex and require at least 90% of the 19 deposited <5 Å epitope residues (domain IV, C557–C605) to be recovered. Only if the reference qualifed would candidate complexes be trusted for Prodigy scoring.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** reviewer-confirmed gates and pre-specified honest no-claim fallback

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f.json), [workflow record](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/workflow.md), [input manifest](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/input_manifest.json), [run code (`execution/run_001/code/e2_pilot.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/execution/run_001/code/e2_pilot.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Defined a reference-first decision and an explicit no-claim fallback.

The hierarchy (`antibody-specialist` → coordinator `monoclonal-antibody-design` `sa-0-46756490`, 11 delegation records) produced an antigen dossier (Carter 1992, Kelley 1992, Cho 2003 1N8Z, PMC4156330 epitope loops, HER2 subdomain boundaries), a tool assessment, and a multi-workflow plan reviewed by `antibody-evidence-reviewer` (`sa-0-5bdd871e`). The reviewer confirmed the chain assignments (A/B = Fab light/heavy, C = HER2 607-aa SEQRES), VH 120 / VL 107, disulfide–mask disjointness, the 19-residue epitope set, the Ab-SELDON 122-aa crop non-comparability, the environment map (AntiBMPNN weights present, PXDesign absent, no PyRosetta), and all five safety gates (reference control, CDR-mask + disulfide + pairing before scoring, dedup, published-value firewall, GPU memory caps). It flagged that structural-quality thresholds were to be frozen only after the pilot and that W2 mutation positions needed an explicit deposited→service mapping assert. The plan pre-specified branches: Protenix no-MSA pilot on the reference (Gate P2), then Branch A ESM re-pilot, Branch B experimental-structure ladder scoring with GearBind/DeepRank-AB, and Branch C an honest no-claim bundle if scoring was impossible.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** failed routes stopped honestly; fallback bundle sha256-verified

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/logs/execution_summary.md), [run code (`execution/run_001/code/e2_pilot.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/execution/run_001/code/e2_pilot.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Ran the reference test and screening, then stopped the failed scoring route.

Protenix `protenix_base_default_v1.0.0` (no MSA, seed 37, full-ECD construct) placed the antibody on the wrong end of HER2: epitope retention 0.00 for the reference and the two W1 candidates, contacts only in domains I–III, ipTM 0.29–0.32. The pilot's `.pdb`-only output finder had falsely marked these runs `NO_OUTPUT_PDB`; the specialist recomputed everything from the retained CIFs, preserved the original pilot report, and re-ran Prodigy with verified chain grouping, reproducing −20.2 / −18.2 / −23.7 exactly. The coordinator rejected Prodigy-only ranking on wrong-pose complexes and the specialist executed that decision rather than weakening the gate after results. Branch A was skipped because `protenix_mini_esm_v0.5.0.pt` is absent and a state-dict scan of both local checkpoints found no ESM keys; the loader would have triggered a prohibited network download. Branch B failed at weight verification: the GearBind ensemble checkpoints (`gearbind0–4.pth`) do not exist anywhere on the host and the env is ABI-broken (numpy 2 vs torch 1.x); DeepRank-AB's editable install points to a deleted source tree and has no weights. Neither was run with untrained weights. The specialist then executed Branch C: 300 raw AntiBMPNN designs funnelled to 8 W1 candidates (292 rejected solely by the zero-new-Cys gate at H103), an 80-candidate 1–3-mutation CDR ladder, PolyXpert polyreactivity and liability-motif screens on all 88 plus reference, and a 5-file bundle with per-file sha256. MAIN verified the bundle on disk (89 × 5 FASTA records, sizes confirmed) and accepted the Boltzmann-lane blocker as a real capability gap in that hierarchy rather than re-delegating.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** verified negative control with stated reason and unblocking routes

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

A useful negative qualification and screening bundle survived. Candidate interaction ranking was unavailable.

The delivered result is a verified negative control: `interaction_score = unavailable` with a stated reason for the reference and all 88 candidates, an empty eligible shortlist, and a `benchmark_comparison.csv` with only non-comparable/invalid rows. The screening observations (zero new Cys, framework identical outside mask, 5 ladder candidates with a CDR N-glycosylation motif, PolyXpert reference VL scoring 0.9977 and therefore uncalibrated) were reported as descriptive only. The report names the three unblocking routes: the Protenix ESM checkpoint, the GearBind weights, or a DeepRank-AB reinstall.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-001/reference.md)
- [Run configuration](../../../config/tasks/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f.json)
- [Workflow record](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/workflow.md)
- [Input manifest](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/logs/execution_summary.md)
- [Run code (`execution/run_001/code/e2_pilot.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/execution/run_001/code/e2_pilot.py)
- [Run code (`execution/run_001/code/e2b_bundle.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/execution/run_001/code/e2b_bundle.py)
- [Run code (`execution/run_001/code/e2b_pilot_report.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/execution/run_001/code/e2b_pilot_report.py)
- [Run code (`execution/run_001/code/patch1.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/execution/run_001/code/patch1.py)
- [Run code (`execution/run_001/code/patch2.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/execution/run_001/code/patch2.py)
- [Run code (`review/bundle_verify_v2_v7.py`)](../../../runs/TASK-001/run_006_antibmpnn_protenix_20261119_163408_0d624f/code/review/bundle_verify_v2_v7.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-001/comparisons/specialist_vs_reference.md)
