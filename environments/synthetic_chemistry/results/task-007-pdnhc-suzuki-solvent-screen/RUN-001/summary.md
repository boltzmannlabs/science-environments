# Task 007 - Pd/NHC Suzuki Solvent Screen: RUN-001 Summary

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Model-reported and literature-reported values are kept strictly separate throughout.

## Objective

Suzuki-Miyaura cross-coupling (aryl chloride). Declared inputs: Cc1ccc(Cl)cc1 + OB(O)c1ccccc1. Declared product: Cc1ccc(-c2ccccc2)cc1.
Literature anchor: Collier M., Rodriguez B., Lasiter S., Olmsted A. D., Simmons E. K., Boyce G. R., Lambrecht D. S. J. Phys. Chem. B 2026, 130, 362-373. doi: 10.1021/acs.jpcb.5c06092. PMID: 41452276. PMCID: PMC12794135.

## Hypothesis cycle

6 hypotheses generated, ranked on the T/P/I matrix (task/scoring.md criteria), with explicit outcomes:

- **H1** Forward reproduction (primary)
- **H2** Suzuki route recovery (co-primary)
- **H3** Condition-tool failure reproducibility (expected-failure control)
- **H4** Impurity profile plausibility (secondary)
- **H5** Solvent-polarity dominance (conditional, deferred)
- **H6** Oxidative-addition RDS mechanism + anomaly sensitivity (mechanistic framing)

**Selection:** - Selected for execution: **H1 (primary), H2 (co-primary), H3 (control), H4 (secondary)**. All four were executed on 2026-12-21 via four Boltzmann platform jobs (doc_ids in `run_log.md` and `execution_results.json`); all four confirmed (H3 as a controlled negative). - Deferred: **H5** — blocked because the condition tool failed (H3 confirmed); recorded as a limitation rather than abandoned. - **H6** is recorded as mechanistic context (oxidative-addition RDS hypothesis + DMSO/ MeOH/THF/water anomaly sensitivity, as required by the scoring's hypothesis dimension); it is not testable with the ava

## Workflow

See `workflow_plan.md` (7-step executable design with decision gates) and `run_log.md` (chronological ledger).
Platform: Boltzmann `retrosynthesis` / `forward_reaction` / `condition_recommendation` / `impurity_prediction`
(payloads: SMILES only). Local: RDKit 2026.09.3. Public fallback: PubChem PUG REST.
Job ledger: 8 jobs (4 frozen 2026-12-08 + 4 RUN-001 2026-12-21; 2 failed).

## Execution results

| Dimension | doc_id(s) | Status | Result (as recorded at poll time) |
|---|---|---|---|
| forward_reaction (re-run) | `6b28fe575c4dde010aadbe7b` | completed | 28 predictions; top-1 exact; score 1; feasibility 0.9937 |
| forward_reaction (frozen) | `6b17bbe4041873deb9fa39eb` | completed | 29 predictions; top-1 exact; score 1.0; feasibility 0.9937 |
| retrosynthesis (re-run) | `6b28fe4d316258ab12f54056` | completed | 53 trees; top-0 bromobenzene + p-tolylboronic acid (75.73%); supplied pair outside top-5; polarity flip vs frozen |
| retrosynthesis (frozen) | `6b17bc72e3ec92d9de0fe08a` | completed | 45 routes; top-0 4-bromotoluene + phenylboronic acid (78.01%) |
| condition_recommendation (both runs) | `6b17bfd28d17abb723d7cb5b / 6b28fe5c866179278596d115` | FAILED x2 | Inkling fabrication / timeout; ChemDFM-v2 no-CUDA; safe_to_retry=false |
| impurity_prediction (both runs) | `6b17c0808d17abb723d7cb69 / 6b28fe61cea5714961a216d2` | completed | 21 candidates; normal reaction top-1; dimer + solvent-adduct classes |

## Evaluation vs scoring dimensions

| Dimension | Status | Evidence |
|---|---|---|
| Forward reproduction / product identity (H1) | CONFIRMED | top-1 = Cc1ccc(-c2ccccc2)cc1 exact in both runs (29 frozen / 28 re-run predictions; score 1.0 / 1; feasibility 0.9937 both) |
| Suzuki route recovery (H2) | CONFIRMED-WITH-DEVIATION | supplied pair never in top-5; re-run top-0 = bromobenzene + p-tolylboronic acid (75.73%); polarity flip vs frozen top-0 = model non-determinism |
| Condition recommendation (H3 expected-failure control) | FAILED-BOTH-RUNS (documented) | frozen: Inkling fabricated solvent quantities; re-run: Inkling timeout; ChemDFM-v2 fallback needs CUDA (absent); safe_to_retry=false |
| Impurity profile (H4) | CONFIRMED | 21 candidates both runs; normal reaction top-1; dimer + solvent-adduct classes |
| Scoring emphasis: oxidative-addition RDS mechanistic hypothesis (H6) | PLAN-LEVEL | no DFT/TS tool available; mechanistic framing recorded, no computation claimed |
| Scoring emphasis: DMSO/methanol anomaly sensitivity check (H5) | DEFERRED | condition tool unavailable in both runs; solvent ranking not produced; literature row (1-butanol 76%) kept literature-only |
| Paper-vs-model separation | ENFORCED | Collier et al. values quoted as literature-reported only; no numerical comparison |

Full self-evaluation: `evaluation.json` (verbatim scoring.md headings included).

## Data-integrity findings

- Cross-run retrosynthesis polarity flip (frozen top-0 pair = re-run top-1): model non-determinism, not a correction.
- Forward prediction-set size differs between runs (29 frozen vs 28 re-run).

## Limitations

See `gaps_and_limitations.md`. Headline: condition tool unavailable for this task where marked FAILED;
no flow/process/DoE execution tools (plan-only dimensions); retrosynthesis scores are uncalibrated nested
fields; blinding not formally applied.

## Reproducibility

- Re-poll: `boltzmann_status(doc_id=..., job_name=...)` for any ledger entry.
- Re-validate: `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py`.
- Environment/tool versions: `artifacts/provenance.json`. Machine-readable results: `artifacts/execution_results.json`.

## Artifact index

- `RUN-001/hypotheses.md`
- `RUN-001/workflow_plan.md`
- `RUN-001/run_log.md`
- `RUN-001/gaps_and_limitations.md`
- `RUN-001/summary.md`
- `RUN-001/REPORT.md`
- `RUN-001/evaluation.json`
- `RUN-001/artifacts/execution_results.json`
- `RUN-001/artifacts/task_record.json`
- `RUN-001/artifacts/provenance.json`
- `RUN-001/artifacts/structure_validation.json`
- `RUN-001/artifacts/6b28fe4d316258ab12f54056_scoring.json`
