# Task 72 — Carbon-negative ammonia production from air: process-integration audit

Folder identifier: `task-072-carbon-negative-ammonia`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Carbon-Negative Ammonia Production from the Air.". *Angewandte Chemie (International ed. in English)* 2025 Sep 15. doi: 10.1002/anie.202423934. PMID: 40741731. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that ammonia synthesis from atmospheric air coupled with direct CO2 capture can achieve carbon-negative emissions, breaking the fossil-fuel dependence of the Haber-Bosch process. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the Haber-Bosch baseline (fossil-fuel H2, high temperature/pressure, CO2 emissions) as the benchmark; (2) Trace the carbon-negative process logic (air capture + renewable H2 + ammonia synthesis) and compare with the paper's integration; (3) Enumerate process liabilities (energy penalty, capture efficiency, ammonia purity) with plausibility labels; (4) Assess which process-engineering parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Ammonia / carbon-negative process |
| Source PMID | 40741731 |
| Reaction/process class | Carbon-negative ammonia production from air: process-integration audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- dinitrogen: `N#N` (N2)
- dihydrogen: `[H][H]` (H2)
- ammonia: `N` (H3N)
- amine absorbent fragment: `NCCN` (C2H8N2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): carbon-negative ammonia from air (Angew. Chem. 2025); direct CO2 capture coupled to ammonia synthesis; fossil-fuel independence; greenhouse-gas reduction. Specific emission/efficiency data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: ammonia synthesis execution; air capture operation; process emission measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. N2, H2, NH3 documented; absorbent fragment canonicalized.
2. Integration memo explains carbon-negative logic vs Haber-Bosch baseline.
3. Liability list includes energy penalty and capture efficiency.
4. Parameter audit marks process simulation as unenactable.
5. No emission number invented; paper values evaluator-only.

## Known limitations

- Process simulation and ammonia synthesis are outside the toolset.
- Air-capture and CO2-coupling integration is not tool-representable.
- Carbon-balance prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| ammonia synthesis execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| air capture operation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| process emission measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Carbon-Negative Ammonia Production from the Air.". *Angewandte Chemie (International ed. in English)* 2025 Sep 15. doi: 10.1002/anie.202423934. PMID: 40741731.
