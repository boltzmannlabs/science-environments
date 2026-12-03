# Matched benchmark protocol — TREM2 reference-guided scFv optimization

Task `task_009_trem2_scfv_design`, run `run_005`, phase `research`. This is a pre-execution
benchmark contract only; no model was run.

## Matched-control protocol

The matched control is the reference scFv re-predicted by the exact pipeline used for
candidates (not the published catalog record). The control must be re-run with the candidate
run and its native scores used for all comparisons:

- reference scFv sequence: `inputs/reference_scfv.fasta` (identity check: submitted sequence
  must match modelled sequence exactly before a prediction is included)
- TREM2 construct: `inputs/trem2_scfv_complex.cif` (same prepared construct, same chain roles)
- prediction: Boltz-2 (Boltz2 2.2.1 struct-filter env), one complex per candidate, identical
  settings to those used for the matched control (same model version, same sampling, same
  chain ordering, no re-optimization of the control between candidate batches)
- scoring: Boltz2 native output only (ipTM, pTM, complex pLDDT, PDE); no external rescore

A prediction is excluded if the modelled sequence is not byte-identical to the submitted
candidate sequence (same rule used in the prior routes).

## Endpoints (native Boltz2, 0–1 scale unless noted)

| endpoint | direction | meaning | required |
|---|---|---|---|
| `ipTM` | higher | inter-chain (interface) confidence | yes |
| `pTM` | higher | overall confidence | yes |
| `pLDDT` | higher | per-residue confidence, complex, raw 0–1 | yes |
| `PDE` | lower | predicted distance error | yes |

Secondary (required for the report, not for ranking): sequence identity vs reference, CDR-mask
edit count, pairwise sequence distance to reference (1 − identity).

Interpretation rule: a candidate "beats the matched control" only if `ipTM > 0.8987` AND at
least one of pTM, pLDDT, PDE is not worse than the control (pTM > 0.9316, pLDDT > 0.9424,
PDE < 0.3989). The prior best candidate `cand067` (ipTM 0.8618) does not beat the control.
Report the full candidate distribution, not only the max. No experimental binding values are
available; do not claim affinity from ipTM/pTM.

## `benchmark_comparison.csv` schema

One row per evaluated candidate (and one row for the matched reference control).

| column | type | description |
|---|---|---|
| `candidate_id` | str | unique candidate id (e.g. `cand067`); control row uses `reference_control` |
| `route` | str | generation route / `control` |
| `sequence` | str | submitted VH-VL scFv sequence |
| `seq_identity_vs_reference` | float 0–1 | sequence identity to reference scFv |
| `cdr_edit_count` | int | edits inside declared CDR masks |
| `ipTM` | float 0–1 | native Boltz2 ipTM |
| `pTM` | float 0–1 | native Boltz2 pTM |
| `pLDDT` | float 0–1 | native Boltz2 complex pLDDT, raw 0–1 |
| `PDE` | float | native Boltz2 predicted distance error |
| `delta_ipTM_vs_control` | float | ipTM − 0.8987 (control row = 0.0) |
| `beats_control` | bool | rule above; control row = false |
| `evaluation_status` | str | `evaluated` / `excluded:<reason>` |

Units and direction are as in the endpoint table. The published catalog values (ipTM 0.90096,
pTM 0.93278, pLDDT 0.92899, PDE 0.39703) are context only and must not be mixed into the
matched-control comparison column.

## Controls and blockers

- Positive control: the reference re-run must reproduce the prior matched control within
  numerical tolerance (ipTM ≈ 0.8987); if it does not, the run settings have changed and all
  comparisons in that run are invalid.
- Negative/low-confidence exclusion: predictions whose modelled sequence ≠ submitted sequence
  are excluded and reported as such.
- No candidate with a verified prediction may be silently dropped; missing evidence is
  reported as missing, not as failure.

## Evaluation-tool requirements for MAIN

- Boltz2 (2.2.1 struct-filter env) run over: 1 reference control + all mask-passing unique
  candidates, native metric extraction from Boltz2 output files.
- Sequence identity check tool (submitted vs modelled, exact string equality on VH/VL).
- No DockQ (no native complex with validated chain maps available); no experimental assays.
- IgDesign / AntiBMPNN / DiffAb / ESMFold are generation tools only, not benchmark endpoints.
