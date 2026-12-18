# Metalloenzyme Optimization Environment — Specification

**Environment ID:** `metalloenzyme_optimization`

This environment optimizes an existing metalloenzyme while preserving a chemically credible catalytic mechanism, the parent-fold integrity and an appropriate metal coordination sphere. Use this guide to take a metalloenzyme-optimization task from the supplied inputs to computational results. Every run is recorded in a `TASK-XXX/run_001_*` pair — a task definition, a run record, and a result bundle — and the sections below describe what each stage is responsible for.

Model-first is the default. A small software/runtime probe is a capability check, not candidate-validation evidence. A production MD or QM calculation is part of an explicitly requested validation stage, not part of Phase I.

## 1. Start with the actual question

Before generating anything or starting a long calculation, record:

- The target enzyme (species, sequence, length, metal, assembly, catalytic residues), its reference structure, and the reaction it catalyzes.
- The intended objective: turnover, thermostability, folding ΔΔG, binding, or another parent-relative endpoint.
- The editable positions, protected residues, and constraints (copper-coordinating ligands, second-shell chemistry, assembled-state integrity, substrate access).
- The allowed design scope: fixed panel, single substitutions, doubles, or a defined design budget.
- Which quantities are primary objectives and which are supporting checks.
- Controls (the unchanged parent, and any supplied comparison controls), the compute/attempt budget and the completion rule.

A fixed-panel task evaluates the complete panel it is given; it does not undergo a design-selection competition. Generate new sequences only when the task asks for design.

The general route:

`verify inputs → prepare structure and metal state → generate candidates → predict structures and properties → validate copper-site fidelity and preservation constraints → rank and freeze → (optional) validation simulations → report`

## 2. Candidate selection and budget

Choose the scale of each stage from the task, candidate diversity, uncertainty and available compute. Record the selection rules and a finite compute/attempt budget before candidate evaluation.

| Stage | What advances | What is saved |
| --- | --- | --- |
| Initial generation | Unique, sequence-valid candidates within the declared budget. | Full sequences, parent relationship, edit traces, generation history. |
| Structural check | Eligibility and structure prediction for each candidate. | Candidate structures, structure-confidence metrics and the validation logic applied. |
| Property prediction | Folding ΔΔG, turnover, solubility or another defined endpoint, matched parent vs candidate. | Per-candidate values, units, uncertainty and raw prediction outputs. |
| Preservation check | Copper-site fidelity, ligand retention, coordination geometry and assembly integrity. | Geometric audit results, ligand maps and exclusion reasons. |
| Final ranking | Apply the declared eligibility, ΔΔG, preservation and diversity rules. | Frozen shortlist, selection rationale and explicit unresolved assumptions. |
| Optional validation | Matched parent/control simulations or QM only when the task requests them. | Simulation/QM outputs, convergence checks and per-candidate outcomes. |

Do not pad the shortlist with invalid candidates. Keep the eligible set and explain selection or exclusion decisions. Record pilot and production separately.

## 3. Phase I — complete the modeling stages first

These stages must be completed before any optional validation stage. Static geometry refinement is allowed; identify it as refinement. No production MD, enhanced-dynamics sampling or QM validation belongs here.

**1. Define the run.** Fix the objective, molecular context (monomer, dimer, tetramer, or its pre-assembly state), protected positions, controls and budget. Record the protocol and metric definitions.

**2. Verify identities.** Check the sequence (accession, length, SHA-256), residue numbering, any mature-chain processing boundary, and the structure's chain/assembly identity. Preserve a complete sequence-to-coordinate map. Reject the run if identity is unresolved.

**3. Prepare the structure and metal state.** Select the parent or candidate structure (experimental or predicted), reconstruct missing regions, and model the catalytic metal in its correct state (identity, oxidation state, coordination geometry). Record copper/zinc/cobalt/nickel identities, donor atoms, protonation states and parent-derived metal–ligand distance tolerances. Distinguish deposited coordinates from rebuilt or predicted models and log every modeled segment.

**4. Prepare the parent.** Build the metallated parent model and verify it against the task's preservation criteria (ligand retention, coordination geometry, parent-like distances). This is the reference for every candidate.

**5. Generate candidates.** Restrict primary screening to single substitutions at non-catalytic, structurally credible positions unless the task declares otherwise. Preserve first-shell metal ligands, catalytic-pocket residues, conserved motif residues and the required assembly interface. Reject loss of ligands, disrupted assembly or unresolved clashes.

**6. Apply sequence checks.** Dedup sequences, reject invalid edits, check motifs and liabilities, and retain rejected entries with reasons.

**7. Predict structures.** Build or refold eligible candidates and assess fold quality, local strain and confidence. Keep parent and candidate structures under the same preparation.

**8. Predict properties.** Run the task's property prediction (folding ΔΔG, turnover, stability, solubility, binding or another declared endpoint) using the same input representations, conditions and scoring definitions for parent and all candidates. Report units and uncertainty. Do not substitute mutation-energy scores, RMSD, confidence or docking scores for the requested quantity.

**9. Validate copper/zinc-site fidelity and preservation.** Check ligand retention, metal–ligand distances, coordination number and geometry against parent-derived tolerances. Use structure-based geometric auditing. Preserve the substrate-access route and catalytic water/proton-transfer network. Reject variants that lose ligands, disrupt the assembly or break parent-like geometry.

**10. Check the parent and controls.** Evaluate the unchanged parent (and any supplied controls) with identical inputs, structures and scoring definitions. Confirm that the parent is the reference for candidate-minus-parent deltas.

**11. Rank and freeze.** Apply the predeclared eligibility, ΔΔG, preservation, diversity and uncertainty rules. Select eligible candidates and record the rationale. Freeze the shortlist before any validation stage; do not re-rank after seeing any downstream results.

No production MD, QM optimization or enhanced-dynamics validation belongs in Phase I.

## 4. Simulation gate — freeze before production

Before creating any production validation jobs, confirm that:

- Each selected sequence and structure satisfies the task's constraints and has an explicit starting model.
- The molecular context, metal state, protonation assumptions and requested observables are defined.
- The parent and required controls are included, and the candidate count is consistent with the frozen plan.
- Every finalist has its model predictions saved, including unfavorable values, uncertainty and any unresolved assumptions.
- A compatible physical or QM model and valid analysis route exist for the requested endpoints.
- The production queue, sampling/extension policy and resource budget are recorded.

An unresolved noncritical prediction can be tested during validation if its interpretation is explicit. Missing identity, unsupported chemistry or an undefined mandatory endpoint needs resolution before the affected job counts as a valid assessment.

Do not overwrite the model ranking after seeing downstream results. Keep model-stage selection and validation-stage findings as separate columns.

## 5. Phase II — use simulations or QM to assess the finalists

Run simulations or QM only when the task explicitly requests them. A small probe or capability check is not validation evidence.

1. **Finalize the physical system.** Check parameters, solvent, ions, bonds, restraints, atom selections and metal-state assumptions. Record the force field, implementation and version.
2. **Run matched parent/control validation.** Build the parent and every finalist under identical conditions, metal state and setup.
3. **Run pilot, then production.** A short pilot is a capability and convergence check. Full-production runs follow the declared plan, not an ad-hoc pilot-to-production hand-off.
4. **Check convergence.** Verify stationarity, drift, ligand retention and geometry tolerances before accepting a production run.
5. **Compare.** Apply the declared final decision rule using the simulation results and keep both the model-stage ranking and the validation result visible.
6. **Report.** Record per-candidate outcomes (`SUPPORTED`, `NOT_SUPPORTED` or `INCONCLUSIVE`) with the metric-based reason. A successful executable run does not by itself validate a prediction.

If a task does not require MD/QM, Phase II is not performed and the run is completed at Phase I with that stated explicitly.

## 6. Methods that fit this objective

Choose methods that answer the task and combine them when they address different parts of it.

| Approach | What it does | What to watch |
| --- | --- | --- |
| Structure prediction (AlphaFold/Boltzmann) | Fold candidates, assess fold confidence and local strain. | A predicted structure is a reasonable starting model; it is not experimental evidence. Keep deposited vs predicted models separate. |
| ThermoMPNN / Thermal_MPNN | Structure-based folding ΔΔG. | Sign convention differs across implementations (negative = stabilizing in most); record which one and what the values mean. Do not derive experimental ΔTm from these outputs. |
| Ligand/substrate docking (AutoDock Vina + meeko) | Rank binding poses/affinities for a defined ligand. | Docking scores are empirical, not binding free energies. Do not exponentiate them to produce Kd or call them affinity. Strip metals unsupported by the docking tool and record that decision. |
| QM / DFT (PySCF, etc.) | Refine the catalytic metal, verify stationarity and compute metal–ligand geometry. | Metal-site geometry must pass convergence gates before downstream work. QM on a local cluster may not be transferable to the full enzyme. |
| MD / OpenMM | Assess parent-fold integrity, copper-site stability and ensemble behavior. | MD requires validated bonded topology and PBC restraints. Diagnostic MD is not validation; a short run is not a production trajectory. |
| Solubility/stability predictors (NetSolP, tembertureTm, etc.) | Estimate solubility and thermal stability. | Predictions are model outputs, not experimental measurements. Docking-scored or coarse predictors should not be called measured stability. |
| Assembly/interface auditing (structure-based) | Verify domain/assembly integrity, buried area, contacts and substrate access. | Geometry is a support tool; it is not a binding free energy. Use actual measured distances against parent tolerances. |

Do not repeat interchangeable predictors without a reason. Use the stages that apply and explain any important omission.

## 7. Practical execution rules

- Use one shared project environment across molecule types and cases. Verify required versions and model weights before relying on them.
- Check the actual CPU, GPU memory, driver, available storage and implementation support. Distribute independent jobs where supported; multiple GPUs do not automatically accelerate every calculation.
- Run long jobs in a persistent session with logs and checkpoints. Record how to reconnect, resume a run and identify its current stage. Save enough metadata to distinguish new production from a restart and avoid counting duplicated frames after recovery.
- Fix routine failures and continue independent work. If a required capability is unavailable, identify a scientifically valid alternative and test it. If the alternative changes the endpoint, record that change and keep its result separate. An unsupported mandatory calculation remains unexecuted rather than receiving a placeholder result.
- Do not search for previously reported optimized variants. If comparison controls are supplied, exclude them from the design set and label them only as controls.
- Keep model-stage evidence separate from validation-stage evidence. A successful executable run is not a validation outcome.
- Record local paths in neither reports nor code; reports and result bundles use relative repo paths.

## 8. Result bundle and recording

Use the output directory specified by the task. Keep generated artifacts separate from task definitions and immutable inputs. The canonical structure is:

```text
results/<task-id>/<run-id>/
  REPORT.md or report.md       # human-readable summary
  metrics.json                  # matched parent/candidate metrics, units and provenance
  shortlist.csv                 # ranked candidates, deltas, uncertainty, exclusion reasons
  variant_manifest.csv          # mutations, combination membership, eligibility
  designed_sequences.fasta      # parent + proposed variants
  benchmark_comparison.csv      # comparison vs controls, scope and comparability decision
  parent_inputs.json            # source records, hashes, residue maps
  ddg_screen_results.json       # raw scored predictions
  evaluation.json               # 4-stage outcome classification (hypothesis_generation / workflow_planning / workflow_execution / outcome) with 0–10 regression
  provenance.json               # relative-path artifact list (id, filename, stored filename, tool, created_at, format, bytes, sha256)
  structures/                   # prepared parent and shortlisted structures with residue maps
  raw/                          # raw prediction and scoring outputs
```

For every metric, retain the system/candidate, value, units, estimator, uncertainty type, raw-artifact path and calculation status. Add `evidence_stage` (or equivalent) so that each result is labeled `MODEL_PREDICTION`, `STATIC_ASSESSMENT` or `SIMULATION_RESULT`. Preserve model/implementation version and seeds. Use a missing value with a reason for an unexecuted or undefined quantity; do not use zero as a placeholder.

The report should say what ran, the number of unique candidates at every gate, which computations completed, what the numerical results show, how reliable they are, and which definitions or inputs remain unresolved. Include a model-prediction-versus-validation table for each evaluated finalist or fixed-case system. Retain unfavorable and inconclusive outcomes. Keep method-dependent diagnostics separate from directly comparable primary outputs.

## 9. Finish cleanly and keep the run independent

For the default design workflow, completion includes the model stages and the required finalist simulations or QM. Model-stage completion alone is screening completion, not simulation validation. A fixed-case task is complete when its own mandatory calculations have run and its numerical outputs and execution evidence are saved. Preparation alone, a pilot or an unexecuted script is not completed production.

For blind execution, use this guide, the task, supplied input-only records, authoritative structure/sequence data and implementation documentation. Do not search for case papers, supplements, stored answers, earlier outcome tables or prior conversation logs. Keep file discovery inside the permitted task, input, software and run-output locations.

Freeze the final results and their hashes before a separate evaluator reads comparison material. Definitions and input choices stay fixed during that later comparison. If two quantities are not comparable, report the mismatch rather than modifying the completed run to fit an answer.

The final deliverable is an auditable computational result: the requested quantities, the physical and numerical definitions behind them, and the files needed to rerun the calculation.
