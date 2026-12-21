# Task 17 — Continuous-flow nitrofurantoin/nifuroxazide synthesis with in-line acetyl nitrate: hazard-aware route design

Folder identifier: `task-017-flow-nitrofuran-nitrating-hazard`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Continuous Flow Synthesis of Nitrofuran Pharmaceuticals Using Acetyl Nitrate.". *Angewandte Chemie (International ed. in English)* 2025 Jun 17. doi: 10.1002/anie.202501660. PMID: 40192450. PMCID: PMC12171659. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that generating acetyl nitrate in-line (from acetic anhydride + fuming nitric acid with catalytic H2SO4) in a continuous-flow generator avoids accumulation of the nitrating agent and enables safe, scalable nitration of furan substrates en route to best-selling nitrofurans. Hypothesis to be tested, not established.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the nitrofuran products (nitrofurantoin, nifuroxazide, nifurtimox, nitrofurazone) and the furan precursors; (2) Map the paper's multi-reactor sequence (R1–R4, in-line IR monitoring, hydrazine condensation) onto a tool-verifiable route representation; (3) Assess which steps of the sequence are amenable to the available planning tools versus which require flow-chemistry-specific knowledge; (4) Enumerate hazard-relevant design features (in-line generator, equimolarity control via IR, residence-time control) and classify them as hazard-mitigation measures. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Continuous flow / hazardous reagents |
| Source PMID | 40192450 |
| Reaction/process class | Continuous-flow nitrofurantoin/nifuroxazide synthesis with in-line acetyl nitrate: hazard-aware route design |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- furan-2-carbaldehyde: `O=Cc1ccco1` (C5H4O2)
- 5-nitrofuran-2-carbaldehyde: `O=Cc1ccc([N+](=O)[O-])o1` (C5H3NO4)
- nitrofurantoin: `Nc1nnc(NC(=O)N2CC(O)CO2)o1` (C6H9N5O4)
- nifuroxazide: `O=C(O)/C=C/c1ccc([N+](=O)[O-])o1` (C7H5NO5)
- nitrofurazone: `Nc1nnc(/C=C/C(=O)Nc2ccc([N+](=O)[O-])o2)o1` (C9H7N5O5)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): acetyl nitrate generated from neat Ac2O (5 equiv vs HNO3, 0.82 mL/min) + fuming HNO3 with 3 mol% H2SO4 (0.08 mL/min), residence time 40 s at 15 °C; assuming quantitative conversion, output 0.104 mol/h (daily productivity 262 g); reactor R4 effluent merged with hydrazine streams; in-line IR monitoring maintains equimolarity; demonstrated on nifuroxazide, nifurtimox, nitrofurantoin, nitrofurazone. Exact per-step yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: acetyl nitrate generator operation; residence-time/flow control; calorimetry and ARC screening; in-line IR monitoring. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. All four nitrofuran structures parse and match by canonical identity.
2. Sequence map identifies the in-line acetyl nitrate generation step as a distinct unit operation.
3. Hazard features include at least: in-situ generation (no accumulation), residence-time control, in-line monitoring.
4. No reactor dimensioning, throughput or PMI numbers are invented; all such quantities labeled paper-reported or unavailable.
5. Explicit disclosure that flow chemistry and calorimetry are not enactable with the toolset.

## Known limitations

- Acetyl nitrate and fuming HNO3 are not SMILES-representable reagents; the toolset cannot carry them.
- Residence time, flow rates and reactor volumes are outside condition_recommendation's interface.
- Calorimetric/hazard characterization (DSC, ARC) is unavailable; hazard discussion must be literature-grounded only.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| acetyl nitrate generator operation | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| residence-time/flow control | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI |
| calorimetry and ARC screening | ORCA (free DFT); xtb / GFN2-xTB (free semiempirical); Materials Project / OQMD / AFLOW (open DFT databases) |
| in-line IR monitoring | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Continuous Flow Synthesis of Nitrofuran Pharmaceuticals Using Acetyl Nitrate.". *Angewandte Chemie (International ed. in English)* 2025 Jun 17. doi: 10.1002/anie.202501660. PMID: 40192450. PMCID: PMC12171659.
