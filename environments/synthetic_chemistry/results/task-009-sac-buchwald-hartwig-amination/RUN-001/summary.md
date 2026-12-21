# Task 009 - SAC Buchwald-Hartwig Amination: RUN-001 Summary

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Model-reported and literature-reported values are kept strictly separate throughout.

## Objective

C-N heteroatom arylation (Buchwald-Hartwig-type). Declared inputs: Ic1ccccc1 + C1CCOCC1 (declared "morpholine"; actually oxane - see data-integrity findings). Declared product: c1ccc(N2CCOCC2)cc1.
Literature anchor: Giannakakis, G., Usteri, M. E., Bugaev, A., Ruiz-Ferrando, A., Akl, D. F., Lopez, N., Fantasia, S., Punterer, K., Perez-Ramirez, J., Mitchell, S. ACS Catal. 2024, 15(1):284-295. doi: 10.1021/acscatal.4c05134. PMID: 39781335. PMCID: PMC11705219.

## Hypothesis cycle

7 hypotheses generated, ranked on the T/P/I matrix (task/scoring.md criteria), with explicit outcomes:

- **H1** Forward reproduction on the frozen payload (primary, falsified)
- **H2** C–N route recovery in retrosynthesis (co-primary)
- **H3** Condition-tool failure (expected-failure control)
- **H4** SAC/flow dimensions non-executable (disclosure hypothesis)
- **H5** Impurity plausibility (secondary)
- **H6** Corrected-reagent hypothesis (failure recovery)
- **H7** Halide reactivity trend + Pd(II) nominal-state mechanism (context)

**Selection:** - Selected: **H2 (spine), H1 (falsifiable probe — falsified and documented), H6 (recovery — confirmed), H3 (control), H4 (disclosure), H5 (supporting), H7 (mechanistic context)**. - Execution mode: verification run reusing the frozen 2026-12-08 records, plus ONE bounded corrected re-submission (H6; single new doc_id; no frozen record overwritten). The frozen forward payload was re-polled live on 2026-12-21 and the H1 falsification reproduced exactly (32 predictions, C–C top-1, target absent). The retrosynthesis JSON was not re-downloaded this run (frozen README record cited; disclosed in `gaps

## Workflow

See `workflow_plan.md` (7-step executable design with decision gates) and `run_log.md` (chronological ledger).
Platform: Boltzmann `retrosynthesis` / `forward_reaction` / `condition_recommendation` / `impurity_prediction`
(payloads: SMILES only). Local: RDKit 2026.09.3. Public fallback: PubChem PUG REST.
Job ledger: 5 jobs (4 frozen 2026-12-08 + 1 RUN-001 2026-12-21; 1 failed).

## Execution results

| Dimension | doc_id(s) | Status | Result (as recorded at poll time) |
|---|---|---|---|
| forward_reaction (corrected re-run) | `6b290b20316258ab12f543d4` | completed | input Ic1ccccc1.C1COCCN1 (true morpholine): 15 predictions; top-1 N-phenylmorpholine EXACT; score 1; feasibility 0.999 |
| forward_reaction (frozen) | `6b17c8fc041873deb9fa3aca` | completed-mismatch | input C1CCOCC1 (oxane): 32 predictions; top-1 2-phenyloxane; declared target not in top 2; input-spec bug documented |
| retrosynthesis (frozen) | `6b17c5aa041873deb9fa3a8d` | completed | 49 routes; top-0 Ullmann-Goldberg (bromobenzene + morpholine); no iodobenzene route in top-10 |
| condition_recommendation (frozen) | `6b17ca264f4a80ef1c5b8634` | FAILED | Inkling timeout; ChemDFM-v2 no-CUDA |
| impurity_prediction (frozen) | `6b17c989e3ec92d9de0fe15b` | completed | 16 candidates; biaryl/over-reaction + dimer feasibility 0.4-0.7 |

## Evaluation vs scoring dimensions

| Dimension | Status | Evidence |
|---|---|---|
| Forward reproduction on frozen payload (H1) | FALSIFIED-AND-DOCUMENTED | frozen input C1CCOCC1 is oxane; top-1 2-phenyloxane is correct for that input; declared morpholine target not in top 2; README records a genuine tool limitation |
| Corrected-reagent recovery (H6) | CONFIRMED | doc_id 6b290b20316258ab12f543d4 (Ic1ccccc1.C1COCCN1): top-1 N-phenylmorpholine EXACT; 15 predictions; score 1; feasibility 0.999 |
| C-N route recovery (H2) | CONFIRMED | frozen retro top-0 = Ullmann-Goldberg (bromobenzene + morpholine); 49 routes; no iodobenzene route in top-10 |
| Condition-tool failure (H3 control) | FAILED (documented) | Inkling timeout; ChemDFM-v2 no-CUDA; not re-run (platform limitation, reproduced across tasks) |
| Impurity plausibility (H5) | CONFIRMED | 16 candidates; normal reaction top-1; biaryl/over-reaction + dimer feasibility 0.4-0.7 |
| Scoring emphasis: I > Br > Cl trend (H7) | DISCLOSURE-ONLY | single-pair jobs only; trend is literature context, not tool-tested |
| Scoring emphasis: heterogeneous catalyst disclosure (H4) | DISCLOSURE-ONLY | Pd1@C3N4 has no encoder on the platform |
| Paper-vs-model separation | ENFORCED | Giannakakis et al. quoted as literature-only |

Full self-evaluation: `evaluation.json` (verbatim scoring.md headings included).

## Data-integrity findings

- DATA-INTEGRITY: README "morpholine" SMILES C1CCOCC1 is tetrahydropyran/oxane (C5H10O, PubChem 8894; morpholine = C4H9NO, CID 8083). Frozen forward job answered the wrong question correctly (2-phenyloxane).
- Corrected re-run 6b290b20316258ab12f543d4 (Ic1ccccc1.C1COCCN1): top-1 N-phenylmorpholine EXACT, score 1, feasibility 0.999. Both records reported side by side; frozen record preserved.
- Frozen record documents the forward mismatch as a genuine tool limitation for this heteroatom-coupling pair.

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
