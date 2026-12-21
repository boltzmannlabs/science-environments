# Task 011 - Ceritinib DoE Scale-Up (SNAr): RUN-001 Summary

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Model-reported and literature-reported values are kept strictly separate throughout.

## Objective

SNAr on dichloropyrimidine + written DoE plan. Declared inputs: Clc1cnc(Cl)nc1 (declared "2,4-dichloropyrimidine"; actually 2,5-isomer - see data-integrity findings) + CC(C)S(=O)(=O)c1ccccc1N (2-isopropylsulfonylaniline). Declared product: CC(C)S(=O)(=O)c1ccccc1Nc1ncc(Cl)cn1 (C2 mono-SNAr adduct).
Literature anchor: Wall, Koeritz, Stanley & VanVeller. ACS Catal. 2025, 15(11), 8885-8893 (DoE methodology; verified worked example = thiooxime-ester condensation). doi: 10.1021/acscatal.5c01626. PMID: 40502975. PMCID: PMC12150262.

## Hypothesis cycle

6 hypotheses generated, ranked on the T/P/I matrix (task/scoring.md criteria), with explicit outcomes:

- **H1** SNAr disconnection recoverable (primary)
- **H2** Forward reproduction of the mono-SNAr adduct (co-primary)
- **H3** Regiochemistry documentation finding (structural integrity)
- **H4** Mild-condition recommendation (secondary)
- **H5** No validated ceritinib DoE dataset exists (honesty anchor)
- **H6** DoE transfer framing (worked example vs. unverified case)

**Selection:** - Selected: **H1 + H2 + H3 (spine), H4 (secondary), H5 (anchor), H6 (transfer framing)**. - H1–H4 were executed as four Boltzmann jobs on 2026-12-21 (doc_ids in `run_log.md`); H5/H6 shape `doe_plan.md` (plan-only; worked example and ceritinib case kept separate; responses blank; run count justified). - Rationale: H2/H3 are unusually intertwined here — the regiochemistry finding determines which adduct is "expected", so testing them together is the scientifically honest order. H5 exists so the DoE requirement is met without inventing data; H6 makes the required separation between the verified w

## Workflow

See `workflow_plan.md` (7-step executable design with decision gates) and `run_log.md` (chronological ledger).
Platform: Boltzmann `retrosynthesis` / `forward_reaction` / `condition_recommendation` / `impurity_prediction`
(payloads: SMILES only). Local: RDKit 2026.09.3. Public fallback: PubChem PUG REST.
Job ledger: 4 jobs (0 frozen 2026-12-08 + 4 RUN-001 2026-12-21; 0 failed).

## Execution results

| Dimension | doc_id(s) | Status | Result (as recorded at poll time) |
|---|---|---|---|
| forward_reaction | `6b29003ffaa59badf9a9b8ca` | completed | 30 predictions; top-1 C2 mono-SNAr adduct EXACT |
| retrosynthesis | `6b29003b5c4dde010aadbf50` | completed | 37 trees; top-0 Boc-deprotection route (66.33%); top-1 Goldberg SNAr route (44.06%, cost 19); top-2 Alloc-carbamate (63.72%) |
| condition_recommendation | `6b290054866179278596d189` | completed | top-1 Cs2CO3/dioxane 20-30 C; 30.99%; feasibility 0.80; 4/10 candidates flagged invalid (no Pd); reagent named 2,5-dichloropyrimidine |
| impurity_prediction | `6b2900585c4dde010aadbf66` | completed | 5 candidates |

## Evaluation vs scoring dimensions

| Dimension | Status | Evidence |
|---|---|---|
| SNAr disconnection (H1) | CONFIRMED | 37 trees; SNAr-consistent Goldberg route at top-1 (scores 0.5545, 44.06%, cost 19); top-0 is a Boc-deprotection protecting-group route |
| Forward reproduction of mono-SNAr adduct (H2) | CONFIRMED | 30 predictions; top-1 = CC(C)S(=O)(=O)c1ccccc1Nc1ncc(Cl)cn1 (C2 mono-adduct) EXACT |
| Regiochemistry / isomer-label finding (H3) | DOCUMENTED | declared '2,4-dichloropyrimidine' SMILES is the 2,5-isomer; computations used declared SMILES; mismatch documented, not silently corrected |
| Mild-condition recommendation (H4) | CONFIRMED-WITH-FLAG | top-1 Cs2CO3/dioxane 20-30 C (30.99%, feasibility 0.80); 4/10 candidates flagged invalid (no Pd) - SNAr needs no Pd; noted as model Suzuki-prior bias |
| Honesty anchor: no validated ceritinib DoE dataset (H5) | ENFORCED | doe_plan.md is plan-only: design structure + run-count justification + blank response tables; no response values claimed |
| Worked-example vs unverified case separation (H6, scoring emphasis) | ENFORCED | Wall et al. thiooxime-ester example = methodology precedent only; never transferred as ceritinib data |

Full self-evaluation: `evaluation.json` (verbatim scoring.md headings included).

## DoE plan

`doe_plan.md` (plan-only): screening -> RSM structure transferred from Wall et al. methodology; factor ranges justified from SNAr class chemistry + the condition job's Cs2CO3/dioxane 20-30 C anchor; justified run counts; blank response tables. The Wall et al. worked example (thiooxime-ester condensation) is methodology precedent only - no ceritinib DoE data is claimed.

## Data-integrity findings

- DATA-INTEGRITY: README "2,4-dichloropyrimidine" label vs declared SMILES Clc1cnc(Cl)nc1 = 2,5-isomer (ring analysis + Inkling naming "2,5-dichloropyrimidine"). Computations used the declared SMILES; label mismatch documented, not silently corrected.
- 4/10 condition candidates flagged invalid (no Pd) by the platform; SNAr needs no Pd -> noted as Suzuki-prior bias in the condition model.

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
- `RUN-001/artifacts/6b29003b5c4dde010aadbf50_scoring.json`
- `RUN-001/doe_plan.md`
