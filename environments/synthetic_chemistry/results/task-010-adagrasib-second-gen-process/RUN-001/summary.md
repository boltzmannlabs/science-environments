# Task 010 - Adagrasib Second-Generation Process: RUN-001 Summary

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Model-reported and literature-reported values are kept strictly separate throughout.

## Objective

Amide coupling (fluoroacrylamide warhead formation). Declared inputs: OC(=O)C(F)=C (2-fluoroacrylic acid, sodium salt per paper) + CN1CCCC1COc1nc2c(c(N3CCNC(CC#N)C3)n1)CCN(c1cccc3cccc(Cl)c13)C2 (aminopiperazine fragment). Declared product: C=C(F)C(=O)N1CCN(c2nc(OCC3CCCN3C)nc3c2CCN(c2cccc4cccc(Cl)c24)C3)CC1CC#N.
Literature anchor: Chen et al. Org. Lett. 2023, 25(6), 944-949 (MRTX849/adagrasib synthesis). doi: 10.1021/acs.orglett.2c04266. PMID: 36723667. PMCID: PMC9942190.

## Hypothesis cycle

5 hypotheses generated, ranked on the T/P/I matrix (task/scoring.md criteria), with explicit outcomes:

- **H1** Amide/warhead disconnections recoverable (primary)
- **H2** Forward reproduction from the disconnected pair (co-primary)
- **H3** T3P-class coupling recommendation (literature-aligned)
- **H4** Warhead-relevant impurity classes flagged (secondary)
- **H5** Scale-up dimensions non-executable (disclosure hypothesis)

**Selection:** - Selected: **H1 + H2 + H3 (spine), H4 (secondary), H5 (disclosure anchor)**. - All executable hypotheses (H1–H4) were executed as four Boltzmann jobs on 2026-12-21 (doc_ids in `run_log.md`); H5 is addressed in `workflow_plan.md` and `gaps_and_limitations.md` with plan-only content. - Rationale: this task's scoring weights route recovery, product identity, condition plausibility and impurity discussion; H1–H4 map one-to-one onto those dimensions, and H5 prevents fabricated process claims where no tool exists.

## Workflow

See `workflow_plan.md` (7-step executable design with decision gates) and `run_log.md` (chronological ledger).
Platform: Boltzmann `retrosynthesis` / `forward_reaction` / `condition_recommendation` / `impurity_prediction`
(payloads: SMILES only). Local: RDKit 2026.09.3. Public fallback: PubChem PUG REST.
Job ledger: 4 jobs (0 frozen 2026-12-08 + 4 RUN-001 2026-12-21; 0 failed).

## Execution results

| Dimension | doc_id(s) | Status | Result (as recorded at poll time) |
|---|---|---|---|
| forward_reaction | `6b290037faa59badf9a9b8c2` | completed | 29 predictions; top-1 adagrasib EXACT; model score 0.9999963 |
| retrosynthesis | `6b290032316258ab12f540e0` | completed | 10 trees; top-0 amide disconnection -> C=C(F)C(=O)O (cost 143.11); top-1 acid chloride (400.11); top-2 pre-acylated FGI (311.0) |
| condition_recommendation | `6b29004a30fb54a41b508aaa` | completed | all 10 candidates T3P-based; top-1 47.94%; feasibility 0.82; literature-aligned (paper: T3P 85%, kept separate) |
| impurity_prediction | `6b29004ffaa59badf9a9b8d4` | completed | 22 candidates; nitrile hydrolysis, warhead dimer/oligomer, Michael-adduct, ammonium/Mg salt classes |

## Evaluation vs scoring dimensions

| Dimension | Status | Evidence |
|---|---|---|
| Amide/warhead disconnection (H1) | CONFIRMED | 10 trees; top-0 = amide disconnection -> C=C(F)C(=O)O + aminopiperazine fragment (cost 143.11); top-1 acid chloride (cost 400.11); top-2 pre-acylated piperazine FGI |
| Forward reproduction (H2) | CONFIRMED | 29 predictions; top-1 = adagrasib EXACT; model score 0.9999963 |
| T3P-class recommendation (H3) | CONFIRMED-LITERATURE-ALIGNED | all 10 condition candidates T3P-based; top-1 T3P/Et3N water/EtOAc 0-10 C; predicted yield 47.94%; feasibility 0.82 |
| Warhead impurity classes (H4) | CONFIRMED | 22 candidates incl. nitrile hydrolysis, warhead dimer/oligomer, Michael-adduct, ammonium/Mg salt classes (recorded at poll time) |
| Scoring emphasis: paper-vs-model yield separation | ENFORCED | 47.94% (model) never numerically compared to 85% (paper, T3P + sodium (fluoro)acrylate salt); alignment qualitative |
| Scale-up dimensions (H5) | PLAN-ONLY | crystallization / genotoxicity control / economics: no tools; no fabricated numbers |

Full self-evaluation: `evaluation.json` (verbatim scoring.md headings included).

## Data-integrity findings

- Model predicted yield (47.94%) and paper isolated yield (85%) kept strictly separate; alignment (T3P, low-T activation) qualitative only.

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
- `RUN-001/artifacts/6b290032316258ab12f540e0_scoring.json`
