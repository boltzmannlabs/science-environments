# task_017 — pre-execution benchmark protocol and comparability assessment

Status: PRE-EXECUTION. No MAIN outputs exist for this run (`run_001_subagent_20261128T051639Z`). This document is a completion contract for MAIN, not an interpretation of results. The older `20261112_tnfrsf9_igdesign_reconstruction` run is prior evidence only and is not this run's output.

Sources (evidence, not authority):
- Task definition `task_017_tnfrsf9_igdesign_cdr_redesign.md` (sha256 e4d776bbcb568415e4bea1a441844a2a72ec5877b0181d4a89a31c222ba6994c).
- Released benchmark `benchmark/monoclonal_antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/reference.md` (benchmark sha256 8318381da6e02e5fa968ea431d89910f3e209f5582bf0dba8977b3eb620ccc7f; source CSV sha256 5b805d1ee43902b4f0a8520085fb1c2921776f4d8620b70ff046789b4525619c).
- `ENVIRONMENT_SPEC.md` (sha256 13ab42a290732b930361ca5f7c6ab67a81b24a43bb62c10a9130d7d69a4c6e47) and task-family results/benchmark READMEs.
- Sibling IgDesign comparisons (task_013, task_014) for established column/aggregation conventions — conventions only, not task_017 values.
- comparison-guidance.md (monoclonal-benchmark-analysis skill).

## 0. Endpoint table (stable IDs; MAIN completion contract)

| Endpoint ID / stage | Scientific meaning | Definition / units / direction | Format / construct | Control / reference | Required data | Calculator | Sampling / aggregation | Uncertainty | Match conditions | If missing |
|---|---|---|---|---|---|---|---|---|---|---|
| E01 identity/validity | VH/VL pair, antigen, structure, numbering verified | Categorical PASS/FAIL; no numeric | 6MI2 A=VH, B=lambda VL, C/D/E/F antigen copies; paired VH/VL, antigen-conditioned | Source `Utomilumab-TNFRSF9.csv` + 6MI2 | Verified chain map, antigen sequence, CDR numbering, declared HCDR3-only vs HCDR123 | MAIN identity check | Per run, frozen before generation | n/a (verification) | Same construct across all arms | Blocking: do not design |
| E02 seq_validity | Edits confined to declared mask; protected positions and VL intact | Reject any off-mask edit; count of violations (0 required) | VH CDR scope; entire VL protected | Unmodified Utomilumab reference | Design mask, protected-residue set, per-candidate sequences | MAIN mask diff | Per candidate | n/a (deterministic) | Identical mask/protected set for reference and candidates | Candidate excluded from ranking |
| E03 recovery_1shot | Native per-CDR amino-acid recovery, one sample | AAR = matched editable positions / editable positions; higher; per CDR HCDR1/2/3 and joint HCDR123 | Masked native reconstruction; native editable seq retained in evaluator | Native Utomilumab sequence | Native seq, evaluated positions, 1 sample/scope | MAIN AAR calc | Mean & max AAR, n=1, n_full_recovery per CDR/scope | Report sampling rule; n=1 has no variance estimate | Native seq retained in evaluator; boundaries identical to candidates | Unavailable; not zero |
| E04 recovery_bo100 | Native per-CDR amino-acid recovery, best of 100 | Same AAR; max over 100 samples; keep separate from E03 | As E03 | Native Utomilumab sequence | 100 samples/scope | MAIN AAR calc | Mean & max AAR, n=100, n_full_recovery | Max is an order statistic, not a mean | Same as E03; 1-shot never pooled into bo100 | Unavailable; not zero |
| E05 scrmsd_predictor | Predictor-specific structural consistency per region | scRMSD in Å, lower; HCDR1/2/3/123 + Fv, per predictor | Reference and candidates under identical structural prep | Recomputed unmodified reference control under identical settings | Predictor models, atom set, alignment fit, region definitions | MAIN structural evaluator | Per candidate and per control; report mean/range as applicable | Per-sample variability; failed predictions reported, not dropped | Same predictor version/weights, atoms, alignment, conditioning, seeds, boundaries | Unavailable; not zero |
| E06 ranking | Reference-relative candidate selection | Rank on matched differences to control; no universal composite | Eligible nonduplicate pairs | Recomputed reference control | E02–E05 outputs, diversity, criteria frozen before generation | MAIN ranking | Prospective ranking separate from retrospective oracle | Report tie-breaking and criteria | Frozen criteria; no relaxed cap/alignment/selection rule | No valid ranking |

Requested endpoints: E01–E06 all required. Optional: none required by this task. Not applicable: experimental affinity/function, immunogenicity, DockQ-vs-native docking accuracy (no suitable native-complex re-computation requested and no experimental endpoint declared), predicted KD, 0–100 composite.

## 1. Exact matched-control requirements (E05)

MAIN MUST evaluate the unmodified Utomilumab reference and every candidate through one identical structural pipeline. Freeze and record BEFORE generation:

- Structural preparation: same input complex/prep (6MI2, chains A=VH, B=lambda VL, C/D/E/F antigen copies), same construct (declared fragment or full-antibody), same hydrogens/protonation, same cropping, same chain extraction. Antigen conditioning and receptor identity/extracellular construct retained.
- Predictor identity: same named predictor AND same version/weights/checkpoint per row (ABB2, ABB3, ABB3-LM, ESMFold are distinct predictors; never swap). Any reimplementation must be labelled as such, not treated as an official metric.
- Atoms: same atom selection for RMSD (sibling convention is Cα; task_017 must declare and hold it constant).
- Alignment: same fit set and method (sibling convention: single Kabsch fit on VH non-CDR framework + complete VL, then region scRMSD). Identical for reference and candidates.
- Evaluated regions: same HCDR1/HCDR2/HCDR3/HCDR123 boundaries and same Fv definition. Boundaries must be verified for this construct from its numbering; do not inherit task_013/task_014 positions.
- Conditioning: same backbone conditioning retained; same paired VH/VL; for single-chain predictors (e.g. ESMFold-style VH–linker–VL) declare and apply identical linker handling to all arms.
- Sampling/seeds: record candidate count, seeds, sampling budget, and selection criteria; apply identically to reference control and candidates; keep retrospective oracle separate from frozen prospective ranking.
- Native-in-evaluator rule: in masked native reconstruction the native editable sequence must be retained in the evaluator for both the reference control and reconstruction samples.

A failed positive control blocks its comparison. Report discordant predictors rather than selecting a favourable one.

## 2. Computing and reporting recovery / validity / scRMSD

Sequence validity (E02): for each candidate, diff against the unmodified reference; reject any edit outside the declared HCDR3-only or HCDR123 mask; assert entire VL and all protected VH residues unchanged; assert loop lengths retained; assign unique IDs. Report count of violations (must be 0) and exclusion reasons.

Native per-CDR recovery (E03/E04): AAR(CDR) = (# of editable positions in that CDR matching the native residue) / (# editable positions in that CDR). For joint HCDR123 use the length-weighted recovery across all designed positions (union of HCDR1+2+3 positions) over one candidate. Report for each CDR (HCDR1, HCDR2, HCDR3) and joint HCDR123, and for each declared scope.
- 1-shot: 1 generated sample per scope; report mean AAR, max AAR, n=1, n_full_recovery.
- Best-of-100: max over 100 samples per scope; report mean AAR, max AAR, n=100, n_full_recovery.
- The two are separate executions and separate rows; never pool the 1-shot sample into the best-of-100 pool. Maxima for different CDRs need not occur in the same sequence — do not present a per-CDR max as one molecule.

Predictor-specific scRMSD (E05): for each predictor row, compute region scRMSD in Å (lower better) for HCDR1, HCDR2, HCDR3, HCDR123 and Fv, for the recomputed reference control and each candidate, using the identical atoms/alignment/regions of §1. Report the native self-comparison (0.0000 Å by construction) only as a sanity check, never as a result. Report per-sample variability and any failed predictions. Confidence, contacts and humanness are not experimental affinity/function/immunogenicity.

## 3. Comparison with released per-predictor rows; comparability boundaries

Released positive-control scRMSD rows (source-reported, Å; transcribed from hashed CSV 10 Nov 2026):

| Predictor | HCDR1 | HCDR2 | HCDR3 | HCDR123 | Fv |
|---|---|---|---|---|---|
| ABB2 | 0.2646 | 0.3260 | 0.4191 | 0.3459 | 0.3546 |
| ABB3 | 0.4546 | 0.3979 | 0.7384 | 0.5596 | 0.4268 |
| ABB3-LM | 0.4905 | 0.4455 | 0.8773 | 0.6462 | 0.4578 |
| ESMFold | 0.9242 | 0.7900 | 1.9720 | 1.3686 | 1.1179 |

These are the unmodified reference antibody's own per-predictor scores (native/positive-control row vs the reference structure). They are NOT candidate-vs-reference scores and NOT a population benchmark. A single reference-only row does not reproduce a benchmark.

Label each comparison: matched / conditionally comparable / non-comparable / unavailable / not-applicable, with reason.
- Matched only if predictor version/weights, atoms, alignment, conditioning (incl. backbone/antigen), seeds, edit scope and HCDR boundaries all match. MAIN must recompute the reference control under its exact pipeline and confirm agreement with the released row before treating released numbers as an interchangeable control.
- Incomparable if any of: predictor version/checkpoint differs; atom set differs (e.g. all-atom vs Cα); alignment/fit set differs; reference structure/geometry differs (predicted native Fv vs crystal); conditioning differs (antigen-conditioned vs antigen-free, backbone retained vs regenerated, linker handled differently); seeds/sampling differ; HCDR scope or boundaries differ (HCDR3-only vs HCDR123; IMGT vs other numbering); candidate-vs-predicted-reference is compared to reference-vs-crystal (different question).
- Distributional aggregates from the released CSV (sequence-row AAR means/maxima) are aggregates, not candidate measurements or universal thresholds — never assign one to a new molecule.
- Model agreement (candidate close to a predicted reference) is not experimental docking/structural accuracy; DockQ requires suitable native/reference complexes and valid chain/residue maps and is unavailable here unless MAIN supplies them.

## 4. Legitimate use of released values

As context only (no improvement claim): quote the four per-predictor rows to characterise each predictor's reference-level baseline and ranking of difficulty (ABB2 lowest ≈0.26–0.42 Å, ESMFold highest ≈0.79–1.97 Å); use them as a sanity band for MAIN's recomputed reference control.

Must be recomputed under matched settings before any candidate comparison: the reference-control scRMSD for the chosen predictor(s), all candidate scRMSDs, and all native-recovery AARs. Published AAR from the reconstruction benchmark is a dataset aggregate, not this run's 1-shot or best-of-100 result for Utomilumab.

## 5. NOT available yet — must not be presented as results (no MAIN outputs this run)

- Any candidate sequence, candidate count, seed, or selection outcome.
- Any sequence-validity pass/fail, off-mask edit count, or shortlist.
- Any native recovery AAR (1-shot or best-of-100), per-CDR or joint; any n_full_recovery.
- Any MAIN-computed scRMSD (HCDR1/2/3/123 or Fv) for reference, control, or candidate; any per-sample variability.
- Any reference-control recomputation, matched/comparable verdict for actual numbers, or candidate-vs-reference difference.
- Any experimental affinity, KD, binding/functional activity, immunogenicity, or developability measurement.
- Any DockQ or accuracy-vs-crystal result, any composite score.
- HCDR boundaries/protected-residue set for this construct until verified; do not import task_013 (26–33/51–58/97–111) or task_014 (26–33/51–58/97–109) positions as fact.
- Input-pin verification from `input_pins.json` (parent read denied) remains unverified.

Missing values are not zeros; a failed or unrun endpoint is missing/inapplicable.

## 6. Required MAIN columns and ranking procedure

metrics.json (`antibody_design_bundle` expects JSON for this task; sibling tasks used CSV) — required keys/fields:
- Top level: task_id, run_id, target/antigen identity and coordinate status, construct, chain/residue map, declared edit scope (HCDR3-only | HCDR123), CDR numbering/boundaries (per-CDR position lists), protected-residue set, atoms, alignment definition, predictor name+version+checkpoint per row, seeds, sampling budgets, candidate count, selection criteria, provenance, candidate hashes.
- Per candidate: candidate_id, scope, budget (1shot|100), source_file, source_row, hcdr1/hcdr2/hcdr3 sequences, per-CDR AAR, joint HCDR123 AAR, ce_loss fields if produced, and predictor-specific scRMSD_{HCDR1,HCDR2,HCDR3,HCDR123,Fv} with units Å and direction lower.
- Controls: reference-control row under identical settings; native self-comparison noted as 0.0000 sanity check only.
- Keep computed / measured-experimental / source-reported / unavailable / not-applicable values in separate fields.

benchmark_comparison.csv — columns:
`endpoint_id,scope_budget,cdr_or_region,predictor,value,units,direction,source_class,source_scope,n,mean_aar,max_aar,n_full_recovery,reference_control_value,candidate_value,matched_status,comparability_reason`
- `source_class` ∈ {released_source_reported, main_recomputed_control, main_computed_candidate, unavailable, not_applicable}.
- `matched_status` ∈ {matched,conditionally_comparable,non_comparable,unavailable,not_applicable}.
- Released rows carry source_class=released_source_reported, n blank or source-n, and must not be given a candidate_value.
- Recovery rows follow sibling AAR convention (scope_budget like `hcdr3 1-shot`, `hcdr123 best-of-100`; cdr HCDR1/2/3; mean_aar, max_aar, n, n_full_recovery); structural rows carry predictor, region, Å value, and matched_status.

Reference-control ranking procedure:
1. Freeze scope, seeds, criteria and evaluation settings before generation; keep retrospective oracle separate.
2. Recompute the unmodified reference control through the identical pipeline for each chosen predictor; verify identity/control PASS. A failed positive control blocks that predictor's comparison; report it, do not substitute.
3. Filter candidates by E02 (zero off-mask edits, VL/protected residues intact, loop lengths preserved) and deduplicate.
4. For each eligible candidate, record matched-difference vs the recomputed control for each endpoint (ΔAAR = candidate − control, higher better; ΔscRMSD = candidate − control, lower better), per predictor and region. Do not mix predictors or compare a candidate to a released source row directly.
5. Rank on the prespecified prospective criterion (e.g. joint HCDR123 AAR gain with non-worse reference-matched Fv/HCDR3 scRMSD; exact rule must be frozen by MAIN before generation). Report all candidates and the criterion; preserve discordant predictors.
6. State explicitly that recovery and scRMSD do not establish experimental affinity; no binding claim.
