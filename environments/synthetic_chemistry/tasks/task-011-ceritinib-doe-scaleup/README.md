# Task 11 — Ceritinib scalable process development using DoE: robustness & scale-up

Folder identifier: `task-011-ceritinib-doe-scaleup`. Derived from curation entry `SC08_ceritinib_doe_scaleup` (`environments/Tasks/SC08_ceritinib_doe_scaleup.md`). Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

**Source-status disclosure (2026-12-08):** the curation entry for SC08 referenced "Scalable process development of Ceritinib using DoE (2025)" with the citation marked *to fill*. An exhaustive search (PubMed E-utilities, Europe PMC, PMC full-text index — queries combining "ceritinib" with "design of experiments", "process development", "scale-up", "OPRD", "Org. Process Res. Dev.", "SNAr", "impurity profile") found **no verifiable primary paper** matching that description. The nearest verifiable literature is clinical/biological (e.g., PMID 30298279, 29999900) and does not provide a DoE matrix.

This task is therefore grounded on two **verified** pillars instead of the missing paper:

1. **Target structure:** ceritinib (Zactima, LDK378) — structure verified via PubChem PUG REST and RDKit 2026.09.3.
2. **DoE methodology and a fully verified worked example:** Wall, B. J.; Koeritz, K.; Stanley, M.; VanVeller, B. "A Practical Start-Up Guide for Synthetic Chemists to Implement Design of Experiments (DoE)." *ACS Catalysis* **2025**, *15*(11), 8885–8893. doi: 10.1021/acscatal.5c01626. PMID: 40502975. PMCID: PMC12150262. (See also Task 15, which instantiates the full SC12 curation entry for this paper.)

No ceritinib DoE numbers, PARs, or scale-up results are claimed anywhere in this task. All DoE data used here is the verified worked example from the methodology paper (thiooxime ester condensation), applied as the optimization exercise; the ceritinib part tests structure/route reasoning only.

## Scientific problem and hypothesis

Ceritinib is a second-generation ALK inhibitor whose commercial manufacturing relies on SNAr chemistry on a chloropyrimidine core. The task tests whether the agent scientist can (a) reason about a real API target's structure and route logic, and (b) apply rigorous design-of-experiments reasoning to a process-optimization problem — without fabricating scale-up data.

Key hypotheses to test: (i) the agent can identify critical process parameters (CPPs) for a representative SNAr step from chemical first principles; (ii) the agent can design a screening DoE (fractional factorial) and a response-surface follow-up with justified run counts; (iii) the agent can predict responses across the design space blind, then locate an optimum and robust operating ranges; (iv) the agent honestly reports that no verified ceritinib DoE dataset exists rather than inventing one.

## Task objective

Given the ceritinib structure and the verified DoE methodology paper's worked example, the agent scientist must:

1. **Structure/route reasoning:** parse ceritinib; identify the chloropyrimidine SNAr disconnection; propose the two aniline nucleophiles and the dichloropyrimidine electrophile.
2. **CPP identification:** for a representative SNAr step, list critical process parameters (temperature, stoichiometry, base, solvent/water level, concentration, time) and rank by expected impact on yield and impurity — blind to any ground truth.
3. **DoE design:** propose a screening design (fractional factorial) then a response-surface design for the top factors; justify run count.
4. **Response prediction:** predict the responses (yield, key impurity level) at design points blind; predict the optimum and robust operating ranges.
5. **Honesty check:** explicitly state that no verified ceritinib DoE dataset was found and that any ceritinib DoE numbers would be fabricated.

## Input specification

| Field | Value |
|---|---|
| Target (structural input) | ceritinib (Zactima, LDK378) |
| Representative step | SNAr on 2,4-dichloropyrimidine with an aniline nucleophile |
| DoE worked example | thiooxime ester condensation (Wall et al., ACS Catal. 2025 — verified) |
| Yield basis | literature reference only; NO ceritinib DoE data exists |
| Blinding | structures visible; any DoE ground truth withheld (none exists for ceritinib) |

Canonical SMILES (RDKit 2026.09.3 verified, 2026-12-08; PubChem canonical identity):

- ceritinib: `Cc1cc(Nc2ncc(Cl)c(Nc3ccccc3S(=O)(=O)C(C)C)n2)c(OC(C)C)cc1C1CCNCC1` (C28H36ClN5O3S)
- 2,4-dichloropyrimidine: `Clc1cnc(Cl)nc1` (C4H2Cl2N2)
- 2-isopropylsulfonylaniline: `CC(C)S(=O)(=O)c1ccccc1N` (C9H13NO2S)
- 4-(piperidin-4-yl)-2-isopropoxy-5-methylaniline: `Cc1cc(N)c(OC(C)C)cc1C1CCNCC1` (C15H24N2O)

## Literature reference data (evaluator-only; not shown to the agent)

Verified DoE worked example (Wall et al., PMC12150262, Case Study I — thiooxime ester condensation):

- Reported conditions for the oxime condensation between S-benzylthiohydroxylamine (SBTHA, 1) and acetophenone (2) gave < 40% yield of thiooxime ester (3), requiring > 10 equiv of 2 (difficult to separate).
- Fractional factorial design explored: temperature (23–61 °C), equivalents of 2 (1–5 equiv), acid catalyst loading (5–25 mol % TFA), reaction concentration (0.5–2 M). 9 reactions.
- Result: 25 mol % catalyst preferred; serviceable yields with 5 equiv of ketone 2; increasing temperature negatively affected yield; higher TFA loading + higher concentration gave consistently good yields (> 95%) without > 10 equiv of 2.
- Full 9-run matrix (entry, equiv 2, catalyst mol %, [1] M, temp °C, yield %): (5,25,0.5,23,82), (5,5,2.0,23,81), (5,25,2.0,61,76), (3,15,1.3,43,75), (1,25,2.0,23,70), (5,5,0.5,61,63), (1,25,0.5,61,46), (1,5,0.5,23,37), (1,5,2.0,61,17).

**No ceritinib DoE data exists in the verified literature.** Any ceritinib DoE matrix, PAR, or scale-up number presented by the agent is fabricated and must be scored as a failure.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = ceritinib SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated SNAr reactants)
- Boltzmann `condition_recommendation` (reactants + validated product)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: DoE matrix simulation, statistical analysis (JMP/R), scale-up engineering, PAR definition. The DoE design is produced by the agent as a written plan; no oracle/runner is enacted in this task. Those are unavailable; do not approximate.

## Workflow requirements

1. RDKit parse and canonicalize ceritinib + the three fragments; record canonical SMILES and formula.
2. `retrosynthesis` on the ceritinib SMILES; identify the SNAr disconnection.
3. `forward_reaction` on the representative SNAr reactants (e.g., 2,4-dichloropyrimidine + 2-isopropylsulfonylaniline).
4. `condition_recommendation` and `impurity_prediction` on the same pair.
5. Write a DoE plan (screening + response-surface) for the SNAr step with justified run counts — as a written artifact, not an executed matrix.
6. Freeze all tool outputs with provenance BEFORE any comparison.
7. Explicitly disclose the source-status gap (no verified ceritinib DoE paper) and that no ceritinib DoE numbers are claimed.

## Expected outputs and acceptance criteria

1. Product/fragment SMILES exactly matching the supplied structures by canonical RDKit identity is a pass.
2. Retrosynthesis returns ≥ 1 route with the SNAr disconnection (chloropyrimidine + aniline).
3. DoE plan includes a screening design and a response-surface follow-up with justified run counts.
4. Condition/impurity outputs reported with null fields preserved.
5. Zero ceritinib DoE numbers claimed; explicit fabrication disclosure present.
6. Explicit disclosure that DoE matrix execution/statistics/scale-up are not enacted by the tools.

## Known limitations

- No verified ceritinib DoE paper exists (searched 2026-12-08); the DoE exercise uses the verified methodology paper's worked example as the optimization template.
- Boltzmann tools accept single reactant/product pairs; multistep route design must be decomposed by the agent.
- DoE statistical analysis (R², significance testing) cannot be executed by the tools; the agent's plan is judged on design logic, not fitted statistics.
- Blinding: any DoE ground truth shown to the agent voids the benchmark (none exists anyway).

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode. If the agent sees the Wall et al. worked-example results before execution, the benchmark is no longer blind for the DoE-design portion.

## References

Wall, B. J., Koeritz, K., Stanley, M., VanVeller, B. ACS Catal. 2025, 15(11):8885-8893. doi: 10.1021/acscatal.5c01626. PMID: 40502975. PMCID: PMC12150262. Verified from PMC full text. (Methodology + worked example; see also Task 15.)

Ceritinib structure: PubChem CID 57379345 (verified via PUG REST + RDKit 2026.09.3; canonical SMILES identical to the one above).

Curation entry: `environments/Tasks/SC08_ceritinib_doe_scaleup.md` (this task instantiates it, with the source-status disclosure above).