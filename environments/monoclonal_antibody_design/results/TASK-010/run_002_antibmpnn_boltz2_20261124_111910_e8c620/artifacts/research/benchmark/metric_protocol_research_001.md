# Benchmark metric protocol — task_010_chimera_epitope_conditioned_cdr_design (run research_001)

Worker: monoclonal-benchmark-analyst (native run sa-2-224d13f5; parent sa-0-a61b0a87).
Scope: pre-execution benchmark protocol only. No scientific execution performed. MAIN executes all metrics.

## 0. Provenance (all source files pinned at mansoor181/chimera-bench @ c0ada2ff045e1622ef39e4a25db34724813f378a; copies under `sources/`)

- Benchmark reference (canonical, read succeeded under worker grants): `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md` (sha256 26a6fc8d6aeec369b020a0c9c56a2dab9b23a455b0be52ade5e2d94eb8759f01).
- Paper: CHIMERA-Bench, arXiv 2603.13431 (v3). Data: Zenodo record 20598827 (DOI), HF `mansoorbaloch/chimera-bench`, chimera-bench-v1.0, epitope_group split 2338/292/292.
- Executed metric code paths at the pinned commit: `chimera_bench/metrics.py`, `chimera_bench/evaluate.py` (library CLI `chimera-eval`) AND `baselines/chimera_utils.py` + per-baseline `chimera_evaluate.py` (baseline harness that produced the leaderboard CSVs via `scripts/build_leaderboard.py`).

**Primary implementation for published-number comparability = the baselines harness** (`baselines/chimera_utils.py::evaluate_prediction_full`), because `mean_results.csv`/`raad_results.csv` and the README leaderboard derive from it. The library CLI differs (see EP-01 note). Where the two diverge, MAIN uses harness semantics and labels the choice.

## 1. Coordinate/chain/numbering conventions (all endpoints)

- Chain roles: VH, VL, antigen. Antibody CA array = concat(heavy_ca, light_ca); antigen CA separate (`chimera_utils.py`, `evaluate.py::load_natives`). Design outputs must be mapped into this order before scoring; mapping table recorded per target.
- Numbering/CDR boundaries: IMGT default (`--numbering-scheme imgt`), auto-fallback to Chothia only when IMGT CDR length ≠ prediction length (harness auto-detect). CDR-H3 mask = per-residue `cdr_masks` annotation (imgt) from complex_features; boundary convention = source mask, not re-derived.
- `pred_ab_full` construction: native antibody CA coords with CDR-H3 positions replaced by predicted loop coords; if max|pred−native| > 10 Å the loop is pre-aligned to the native frame by Kabsch before insertion (harness rule). Framework CA therefore identical to native by construction — this is the source convention and is retained.

## 2. Endpoint table

| ID | Endpoint | Definition (executable, source-faithful) | Units/direction | Calculator (retain) | Fallback if source unavailable |
|----|----------|------------------------------------------|-----------------|---------------------|-------------------------------|
| EP-01 | CDR-H3 AAR | matches/len over designed vs native CDR-H3 sequence (per-complex .pt stores CDR-level `pred_sequence`/`true_sequence`; harness `aar()`). NOTE: library `evaluate.py` passes full VH+VL concat — NOT the leaderboard path; do not use for the comparator. | fraction, ↑ | `chimera_bench/metrics.py::aar` via `baselines/chimera_utils.py::evaluate_prediction_full` | Reimplement `matches/len(true_seq)`; validate vs `sample_data/complex_features` + retained copies; label "reimplementation, validated" |
| EP-02 | CAAR (contact AAR) | AAR restricted to native CDR-H3 residues whose CA is within 8.0 Å (CA_CUTOFF, symmetric cKDTree) of any antigen CA (CDR-restricted paratope; native contacts). | fraction, ↑ | `metrics.py::caar` + harness contact computation | Same reimplementation discipline; contacts = CA–CA ≤ 8.0 Å |
| EP-03 | CDR-H3 Cα RMSD | Kabsch (SVD, determinant-corrected) Cα RMSD over CDR-H3 residues only, designed vs native loop; requires equal loop length (skip/record otherwise). Alignment = Kabsch on the compared CDR coords themselves (source rule), plus the >10 Å frame pre-alignment of §1. | Å, ↓ | `metrics.py::kabsch_rmsd` | Reimplement per pinned formulas |
| EP-04 | Fnat | \|pred CDR contacts ∩ native CDR contacts\| / \|native CDR contacts\|; residue contacts = (Ab-CDR-residue, Ag-residue) pairs with CA–CA ≤ 8.0 Å, computed symmetrically on pred_ab_full and native. CDR-restricted (framework contacts excluded by design). | fraction, ↑ | `metrics.py::compute_ca_contacts` + `fnat` (harness path) | Reimplementation |
| EP-05 | iRMSD (DockQ input) | Kabsch Cα RMSD over concatenated interface residues = union of Ab-CDR and Ag residues appearing in native CDR contact pairs. | Å, ↓ | `metrics.py::interface_rmsd` | Reimplementation |
| EP-06 | LRMSD (DockQ input; source variant) | Harness: Kabsch Cα RMSD of full antibody (pred_ab_full vs native ab CA). This is NOT classical Basu–Wallner ligand-RMSD (no receptor superposition). Retained for published comparability; classical DockQ (DockQ package) may be computed as a clearly-labeled secondary column. | Å, ↓ | `metrics.py::kabsch_rmsd` via harness | Reimplementation |
| EP-07 | DockQ | (Fnat + 1/(1+(iRMSD/1.5)²) + 1/(1+(LRMSD/8.5)²))/3 with EP-04/05/06 values. | 0–1, ↑ | `metrics.py::dockq_score` | Reimplementation |
| EP-08 | Epitope P/R/F1 | Epitope mask = antigen residues with CA ≤ 8.0 Å of any CDR-H3 CA; true mask from native CDR coords, predicted mask from pred_ab_full CDR coords; P=TP/\|pred\|, R=TP/\|true\|, F1 harmonic; code edge case: both masks empty → 1.0. Same 8.0 Å definition as EP-04 (consistency requirement). | fraction, ↑ | `metrics.py::compute_epitope_mask`/`epitope_metrics` (harness CDR-specific path) | Reimplementation |
| EP-09 | Aggregation | Per-complex values → mean ± std (np.std, ddof=0) over complexes; optional bootstrap 95% CI (seed 42, 10k). Best-of-K = per-metric optimum across the K designs per complex (min for RMSD/iRMSD/LRMSD, max otherwise; `evaluate.py::evaluate_designs`, `build_leaderboard.py` maps `best_*` to leaderboard columns); `median_*` also reportable; model-ranked top-1 reported separately. | — | `metrics.py::mean_std/bootstrap_ci`, `evaluate.py::evaluate_designs` | Reimplementation |

Units/direction summary: AAR, CAAR, Fnat, DockQ, epitope P/R/F1 higher-is-better; Cα RMSD (and iRMSD/LRMSD) lower-is-better (Å).

### Cutoff discrepancy resolution (recorded)
Paper v1 §3.4 and README metadata state 4.5 Å for paratope/epitope dataset annotations (heavy-atom, dataset build); paper v2/v3 §4.2 and all pinned executable code use symmetric CA–CA 8.0 Å for interface/epitope metrics. **Executed definition = CA–CA 8.0 Å (code)**; 4.5 Å applies only to stored dataset annotations, which the harness does not use for these metrics. MAIN must not mix them.

## 3. FROZEN pre-scoring selection rule (checkable; freeze before ANY native-reference scoring)

1. **Candidate budget**: generate exactly K candidates per target before any scoring. Numeric K of the published runs is NOT recoverable from the pinned repo/paper (CONTRIBUTING.md: "Write K files per complex", method-defined). MAIN freezes and records K (and generation seed) in the run record before scoring; any K choice is legal for internal runs but deltas vs published best-of-K carry a K-mismatch caveat.
2. **Dedup**: deduplicate on exact CDR-H3 sequence string identity (full designed loop sequence; loop length fixed to native for comparator metrics, so string identity is well-defined). Record each removed duplicate and its reason.
3. **Shortlist ordering**: rank solely by the design method's own score (model likelihood/energy as emitted by the design tool). Ties broken by deterministic generation order (seed + index). No native CDR-H3 sequence/structure, no interface metric, no antigen-contact score computed against the native complex may inform ordering.
4. **Exclusions recorded with reasons**: protected-region edit, loop-length violation, disulfide disruption, clash (EP-12), duplicate, generation failure.
5. **Selection freeze artifact**: K, dedup rule, ordering rule, exclusion taxonomy and the ordered candidate list (with per-candidate CDR-H3 sequences and design scores) are written to the run record BEFORE the evaluator runs; hash recorded.

## 4. Scope-matched published comparison plan

- Comparator (source-reported, do not recompute): epitope-group test split (292 complexes), CDR-H3, best-of-K mean±sd — MEAN: AAR 0.42±0.15, CAAR 0.21±0.23, RMSD 2.01±0.89 Å, Fnat 0.48±0.31, DockQ 0.63±0.21, F1 0.67±0.29; RAAD: 0.38±0.13, 0.21±0.23, 1.95±0.87, 0.49±0.30, 0.64±0.21, 0.67±0.27.
- Executed scope: the feasibility-filtered target subset agreed with the antigen researcher (filter output pending → comparison scope not yet final). Same K and same per-metric best-of-K rule as our frozen §3; model-ranked top-1 always reported separately.
- **Scope-mismatch rule (mandatory label)**: published values aggregate 292 complexes; our subset is smaller/different → every delta vs published mean±sd is marked "scope-mismatched context, not matched improvement evidence". Per-target z-scores vs (mean, sd) may be reported as context only. Missing subset values are never zeros.
- Committed dev CSVs (`baselines/*/[mean|raad]_results.csv`) are NOT the comparator (they disagree with the leaderboard, e.g. MEAN H3 fnat 0.03±0.04, DockQ 0.57±0.07, AAR 0.37±0.13 vs leaderboard 0.48/0.63/0.42) — comparator = reference.md/leaderboard/paper Table 3 values above.

## 5. Risks and controls

| Risk | Control |
|------|---------|
| Native-reference leakage | Native CDR-H3 sequence/structure exists only inside the evaluator; generation and §3 ordering use only antigen + framework context (the declared masked-reconstruction objective). Selection-freeze artifact (§3.5) audited before scoring. |
| Protected-region edits | Verify: framework (both chains) and full VL identical to reference; disulfide Cys preserved; only CDR-H3 residues differ (edit-scope check). Fail → exclusion + recorded reason. |
| Mapping errors | §1 chain order + IMGT mask from source `cdr_masks`; per-target mapping table (PDB chain → VH/VL/Ag) recorded and checked before scoring. |
| Dedup fairness | Exact-sequence rule applied uniformly before ordering; duplicates counted and reported. |
| Definition drift across candidates | One evaluator invocation over all candidates; identical cutoffs (8.0 Å CA–CA), identical pred_ab_full construction, identical numbering scheme. |
| Length-changing designs | Published-metric comparability requires loop length = native (Kabsch correspondence); out-of-limit or length-changed designs get sequence metrics only and are excluded from RMSD/Fnat/DockQ/epitope with recorded reason. |
| Reimplementation risk | If pinned code cannot be used, reimplement per §2 formulas and validate against retained source copies + `sample_data`; label all such outputs "reimplementation, validated". |

## 6. Design validity checks (per task spec)

- EP-10 Protected edits: framework + light chain unchanged vs reference; required disulfides present.
- EP-11 Loop geometry/length: CDR-H3 length within declared limits AND equal to native for comparator metrics; canonical loop closure sanity (CA–CA i,i+1 ≈ 3.8 Å ± tolerance as reported by the design tool).
- EP-12 Steric clashes (task-local criterion, not in source repo): FAIL if any non-hydrogen heavy-atom pair < 2.0 Å between antibody and antigen or within the designed structure, excluding pairs in the same residue or sequentially adjacent residues. Source pipeline itself uses only CA 8 Å contacts — this check is a task-spec addition and is labeled as such.
- EP-13 Dedup + edit scope: exact CDR-H3 sequence uniqueness; all differences from reference confined to the declared CDR-H3 mask.

## 7. Reconciliation

`research/benchmark/` did not exist at assignment (no surviving record from prior coordinator attempt sa-0-836a13d9, lost to HTTP 429 before dispatch reached this worker). No denial occurred under worker grants: canonical reference.md read succeeded (hash above). This record is the fresh v2.0 leaf record; nothing was overwritten.
