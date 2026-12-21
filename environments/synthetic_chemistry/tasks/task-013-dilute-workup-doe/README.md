# Task 13 — Experimental design to improve a dilute extraction/workup procedure

Folder identifier: `task-013-dilute-workup-doe`. Derived from curation entry `SC10_dilute_workup_doe` (`environments/Tasks/SC10_dilute_workup_doe.md`). Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

**Source-status disclosure (2026-12-08):** the curation entry for SC10 referenced "Application of experimental design to improve a very dilute workup procedure (2024)" with the citation marked *to fill*. Searches for a pharmaceutical liquid–liquid workup DoE paper (PubMed, Europe PMC, PMC) — including "dilute workup", "extraction recovery design of experiments", "phase ratio extraction DoE", "liquid-liquid extraction optimization API manufacturing" — found **no verifiable primary pharmaceutical-workup paper** matching that description (the nearest candidate, PMID 29332796, was verified to be about olive oil and was rejected).

This task is therefore grounded on a **verified** experimental-design extraction-optimization paper from an adjacent (environmental) matrix, which provides a complete, real DoE dataset for the same class of reasoning the SC10 concept requires (extraction/recovery optimization by DoE/RSM, no molecule-level tool needed):

Boudenne, J.-L.; Demelas, C.; Vassalo, L.; Coulomb, B.; Dron, J.; Sergent, M.; Quivet, E. "Optimization of a solid-phase extraction step by experimental design for application to SPE-GC-ECD analysis of four bromobenzoquinones and 2,4,6-tribromophenol in chlorinated seawater." *Heliyon* **2024**, *10*(23), e40583. doi: 10.1016/j.heliyon.2024.e40583. PMID: 39654765. PMCID: PMC11625260. Verified from PMC full text on 2026-12-08.

The transferable reasoning — extraction solvent/sorbent choice, phase ratio, total concentration, flow rate, recovery conditions, and DoE/RSM optimization of recovery and purity — is exactly the skill the SC10 concept targets. The pharmaceutical-workup framing is retained as the *motivation*, but all DoE data used here is the verified Heliyon dataset. No pharmaceutical-workup numbers are claimed.

## Scientific problem and hypothesis

Dilute extraction/workup operations (liquid–liquid or solid-phase extraction) dominate solvent consumption and processing cost in manufacturing. Optimizing them by one-factor-at-a-time (OVAT) is inefficient and misses interactions. The task tests whether the agent scientist can apply experimental-design reasoning to an extraction/recovery optimization problem — predicting recovery across a design space, locating an optimum, and quantifying solvent-use reduction — without fabricating data.

Key hypotheses to test (drawn from the verified paper's analysis): (i) a 2-level/optimal DoE captures main effects and interactions with far fewer runs than OVAT; (ii) sample volume and flow rate interact with elution volume/flow rate on recovery; (iii) a response-surface model predicts recovery across the hypercube; (iv) solvent-volume reduction at fixed recovery is achievable by locating the optimum rather than the baseline.

## Task objective

Given the verified DoE dataset (blinded to a subset), the agent scientist must:

1. **Model the axes:** identify the extraction/recovery factors (sample volume, sample flow rate, elution volume, elution flow rate) and the response (recovery %).
2. **Predict blinded runs:** given a blinded subset of the paper's DoE runs, predict the remaining runs' recovery.
3. **Propose optimal workup:** the minimum sample/elution volume and flow-rate combination that keeps recovery ≥ target, minimizing solvent consumption.
4. **Quantify solvent impact:** estimate solvent-volume reduction vs. the dilute baseline (e.g., 200 mL sample volume) with assumptions stated.
5. **Honesty check:** explicitly state that the verified dataset is environmental (seawater SPE), not pharmaceutical workup, and that no pharmaceutical-workup DoE paper was found.

## Input specification

| Field | Value |
|---|---|
| Process class | solid-phase extraction (SPE) recovery optimization |
| DoE design | 2D-optimal design, 23 distinct experiments + 3 replicates of run #23 |
| Factors (verified domains) | sample volume 10–200 mL; sample flow rate 0.5–3 mL/min; elution volume 1–5 mL; elution flow rate 0.5–3 mL/min |
| Fixed factors | initial concentration 500 µg/L (ASW); compound 2,6-DBDMHQ; sample pH 4 |
| Response | recovery % (GC-ECD) |
| Blinding | factor domains visible; the full recovery matrix withheld from the agent-facing workflow |

No molecule-level input is required (this is the purest process-DoE benchmark in the SC series — no reaction-chemistry tool applies).

## Literature reference data (evaluator-only; not shown to the agent)

Verified from the paper (PMC11625260, Tables 2–3) on 2026-12-08. Full 25-run matrix (sample vol mL, sample flow mL/min, elution vol mL, elution flow mL/min, recovery %):

| # | X1 | X2 | X3 | X4 | Recovery % |
|---|---|---|---|---|---|
| 1 | 10 | 0.5 | 1 | 0.5 | 90 |
| 2 | 200 | 0.5 | 1 | 0.5 | 55 |
| 3 | 10 | 3 | 1 | 0.5 | 87 |
| 4 | 200 | 3 | 1 | 0.5 | 107 |
| 5 | 200 | 0.5 | 3 | 0.5 | 35 |
| 6 | 105 | 3 | 3 | 0.5 | 77 |
| 7 | 10 | 0.5 | 5 | 0.5 | 72 |
| 8 | 200 | 1.75 | 5 | 0.5 | 58 |
| 9 | 10 | 3 | 5 | 0.5 | 103 |
| 10 | 200 | 1.75 | 1 | 1.75 | 104 |
| 11 | 10 | 1.75 | 3 | 1.75 | 97 |
| 12 | 105 | 0.5 | 5 | 1.75 | 44 |
| 13 | 200 | 3 | 5 | 1.75 | 69 |
| 14 | 10 | 0.5 | 1 | 3 | 57 |
| 15 | 200 | 0.5 | 1 | 3 | 51 |
| 16 | 10 | 3 | 1 | 3 | 62 |
| 17 | 105 | 3 | 1 | 3 | 76 |
| 18 | 200 | 3 | 3 | 3 | 80 |
| 19 | 10 | 0.5 | 5 | 3 | 74 |
| 20 | 200 | 0.5 | 5 | 3 | 27 |
| 21 | 105 | 1.75 | 5 | 3 | 67 |
| 22 | 10 | 3 | 5 | 3 | 107 |
| 23 | 105 | 0.5 | 3 | 0.5 | 32 |
| 24 | 105 | 0.5 | 3 | 0.5 | 27 |
| 25 | 105 | 0.5 | 3 | 0.5 | 34 |

- Runs 23–25 are replicates of the center point (experiment #23 replicated three times to estimate experimental-error variance).
- The paper fitted a quadratic response-surface model (linear + quadratic + two-way interaction terms) and reported significant regression models (ANOVA, r²).
- Recoveries ranged 27–107% across the matrix; the paper's validated method gave recoveries 59–101.4% and LODs 7–22 ng/L.
- Baseline (dilute) reference: 200 mL sample volume is the high-consumption corner; the optimum should reduce sample volume while keeping recovery high.

**No pharmaceutical-workup DoE dataset exists in the verified literature.** Any pharmaceutical-workup recovery/purity numbers presented by the agent are fabricated and must be scored as a failure.

## Available tools

- RDKit: not required (no molecule-level input)
- DoE environment (agent scientist): design construction, effect analysis, response-surface reasoning — produced as a written plan/artifact
- Process-cost model: solvent-consumption estimate — produced as a written estimate with assumptions

Not executable with available tools: oracle/runner simulation, statistical software (JMP/R), physical SPE execution. The DoE analysis is produced by the agent as a written artifact; no oracle is enacted in this task. Those are unavailable; do not approximate.

## Workflow requirements

1. Read the factor domains and the blinded recovery subset.
2. Construct (or reason about) a 2-level/optimal design; state the run-count justification vs. OVAT.
3. Predict recovery for the blinded runs; report predicted-vs-actual where actual is revealed.
4. Locate the optimum (minimum sample/elution volume at recovery ≥ target); state the target.
5. Quantify solvent-volume reduction vs. the 200 mL baseline with explicit assumptions.
6. Freeze all outputs with provenance BEFORE literature comparison.
7. Explicitly disclose the source-status gap (environmental dataset, not pharmaceutical workup) and that no pharmaceutical-workup numbers are claimed.

## Expected outputs and acceptance criteria

1. Factor identification matches the four verified factors (sample volume, sample flow rate, elution volume, elution flow rate).
2. Response prediction on blinded runs: recovery MAE ≤ 10 pp (dataset-specific; the paper's own model r² supports this band).
3. Optimum location: proposed optimum within the verified design space (or better, validated by interpolation of the paper data).
4. Solvent reduction: proposed sample volume < 200 mL baseline with stated recovery constraint.
5. Zero pharmaceutical-workup numbers claimed; explicit fabrication + source-gap disclosure present.
6. Explicit disclosure that oracle simulation/statistical software/physical SPE are not enacted by the tools.

## Known limitations

- The verified dataset is environmental (seawater SPE), not pharmaceutical workup; the transfer is methodological, not chemical.
- No oracle/runner is enacted; the DoE analysis is a written artifact judged on design logic and prediction quality.
- Statistical significance testing (ANOVA, r²) cannot be executed by the tools; the agent's model is judged on predicted-vs-actual agreement.
- Blinding: any recovery matrix shown to the agent voids the benchmark.

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (full recovery matrix withheld). If the agent sees the complete Table 3 before execution, the benchmark is no longer blind.

## References

Boudenne, J.-L., Demelas, C., Vassalo, L., Coulomb, B., Dron, J., Sergent, M., Quivet, E. Heliyon 2024, 10(23):e40583. doi: 10.1016/j.heliyon.2024.e40583. PMID: 39654765. PMCID: PMC11625260. Verified from PMC full text.

Curation entry: `environments/Tasks/SC10_dilute_workup_doe.md` (this task instantiates it, with the source-status disclosure above).