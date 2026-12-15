# Task: crispr_base_editing_005

**Task family:** application-aware CRISPR design — **base editing (CBE/ABE, editor
choice)**. **Status:** In Progress; protocol v0.1 (DRAFT gates). Executed evidence:
BE-Hive BE4 external-library efficiency test — weak transfer (Spearman 0.166; see the
[completed-only registry](../benchmark/BENCHMARK_RUNS.md)); bystander-genotype held-out
evaluation not run. Subsumes the prior `crispr-base-editing-environment` single-task
scope. Start from the [general task](001_crispr_design_general.md) for mode routing.

## Description

Guide–editor pairing for a specified base edit: place the target base in the editor
window, enumerate bystanders in-window, choose/predict across editor families, and rank
by intended-edit efficiency vs purity. Endpoints come from BE-Hive-class outcome models;
editor-choice context from DeepBE-class models.

## Target

Resolved per request ([005 example brief](../config/005_base-editing.request.example.json) — PCSK9 ABE strategy class, illustrative only).

- **Default vetoes:** off_target_exact_match, bystander_in_window (window scoped to the
  declared editor).
- **Default weight emphasis:** outcome_quality .35 / on_target .30 / specificity .25 / context .10.

## Design Constraints

*Universal contract from [task 001](001_crispr_design_general.md) applies in full.* Modality-specific layers:

**Editor & window constraints**
- Editor declared per run (ABE/CBE family + editor variant); the **editing window is
  editor-specific and disclosed per model in force** (prior-environment interface
  convention: ABE positions 4–7, CBE 4–8 — editor-specific windows from the model in
  force take precedence and are recorded with every prediction).
- The target base must fall inside the declared window on the correct strand; both-strand
  enumeration with explicit strand mapping (ABE edits A→G on the editable strand — a
  variant on the opposite strand is reached via the complementary base, and the mapping
  is shown in the record, not assumed).

**Bystander & purity constraints**
- All editable bases in each window are enumerated (bystander table) before ranking;
  bystander purity = intended/(intended + bystander-in-window), reported per
  guide–editor pair; hard bystander veto only where the brief sets it — otherwise
  bystander count is a disclosed ranking dimension.
- Bystander outputs are **window-scoped** — they do not prove absence of editing outside
  the window; the predicted fraction of reads with an editing event is **not
  automatically the intended-correction rate** (both rules inherited verbatim from the
  prior base-editing environment).
- For correction requests, a bystander that converts a neighboring pathogenic-relevant
  codon is a veto-class event; silent bystanders are offered as purity-preserving design
  options (ePRIDICT-class silent-bystander convention).

**Model & input constraints**
- Prediction input conventions: 50-nt context (19-nt upstream + 20-nt protospacer +
  3-nt PAM + 8-nt downstream) where wrapped tools require it — orientation verified, and
  the extracted guide/PAM re-checked against the design output.
- Training-distribution provenance is disclosed per run: landing-pad-trained models
  (BE-Hive, BE-DICT) vs endogenous-trained (DeepABE/DeepCBE) vs multi-context
  (BEDICT2.0); efficiencies shift with delivery/chromatin — cross-context extrapolation
  is flagged.
- Each guide–editor–model prediction is a separate result; scores are never compared as
  calibrated probabilities across differently configured models; **no neutral cross-tool
  BE benchmark exists** — self-reported cross-tool claims are not imported as facts.

**Specificity constraints**
- Off-target assessment for base editors differs from nuclease Cas9 (ABE-specific
  off-targets dominate — CHANGE-seq-BE evidence: 98.8% of validated off-targets were
  ABE8e-specific); the off-target layer reports this distinction and is marked
  model-limited until the BE-aware layer is installed.
- Cas9 activity only weakly predicts base-editor activity (Song 2020) — nuclease
  on-target scores are context, never a substitute BE endpoint.

**Licensing**
- DeepBE and yachielab repos have **no license** — research-internal, never
  redistributed; BEDICT2.0 CLI and BE-dataHIVE are the clean local candidates;
  deepcrispr.info portals research-use with provenance-only outputs.

## Required Execution Steps

| Step | What must happen | Required result |
| --- | --- | --- |
| 1. Route + brief | Confirm edit spec (position/ref/alt verified); editor constraint or router. | Confirmed hashed brief. |
| 2. Enumerate | All spacers whose window contains the target base (both strands, orientation mapped). | `candidate_pool.csv`. |
| 3. Bystander enumeration | All editable bases in each window. | Bystander table. |
| 4. Outcome prediction | Intended fraction + purity per guide–editor (model identity disclosed). | Per-pair predictions. |
| 5. E3 off-target | Spacer enumeration + pair scores (BE off-target differs from nuclease — CHANGE-seq-BE evidence; layer marked accordingly). | Off-target record. |
| 6. Gates + rank | Purity-weighted; ±25% stability. | Ranked panel. |
| 7. Deliver | Panel + window/bystander evidence + provenance. | Typed bundle. |

## Expected Output

Deliverables additionally must satisfy the base-editing fidelity pack (harness v0.2): spacer/PAM rows anchored at genomic coordinates, a named gate artifact (`gate_log.json` verdicts or `gate_log.csv` statuses), bystander/enumeration and editor-efficiency artifacts, and per-run `evaluation.json` via `scoring/make_evaluation.py`.

Ranked guide–editor combinations (counted separately from unique spacers) with intended
fraction, purity, bystander table, off-target record, provenance, `NEEDS_EXPERIMENTAL_VALIDATION`.

## Constraints

Simulated edited sequence ≠ all eligible bases edited together; keep each
guide–editor–model prediction a separate result; never compare scores as calibrated
probabilities across differently configured models.

## Important Instructions

- **Published anchors:** BE-Hive (38,538 targets, outcome R≈0.9 / efficiency R≈0.7),
  BE-dataHIVE (460,000+ combos, 5 studies harmonized — fair-comparison substrate),
  DeepBE (63 editors), BEDICT2.0 (R 0.60–0.94). **No neutral BE benchmark exists** —
  cross-tool claims self-reported.
- **Executed evidence (local):** [BE-Hive BE4 any-edit
  efficiency](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) — HEK293T/BE4
  external library, n=9,975; Spearman 0.165766, Pearson 0.176357; conservative
  known-training-20mer/31-nt exclusions. Result record [Run-2](../results/005_base_editing/Run-2_2026-11-12/REPORT.md).
  Run-by-run comparison with the published reference:
  [task benchmark page](../benchmark/005_crispr_base-editing/README.md#run-history-and-comparison); archived records
  [Run-2](../execution_history/before_completed_only_20261112T061830Z/benchmark/005_base-editing/Run-2_2026-11-12/README.md) ·
  [Run-3](../execution_history/before_completed_only_20261112T061830Z/benchmark/005_base-editing/Run-3_2026-11-12/README.md).
- **Gaps:** weak transfer performance — do not use as a validated BE4max
  correction/purity ranker; bystander-genotype held-out evaluation NOT_RUN; unexecuted
  evaluation slots stay `NOT_EXECUTED`.
