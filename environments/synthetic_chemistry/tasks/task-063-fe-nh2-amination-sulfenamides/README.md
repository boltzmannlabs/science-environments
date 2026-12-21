# Task 63 — Fe-catalyzed asymmetric NH2-amination of sulfenamides: stereogenic-at-sulfur feasibility audit

Folder identifier: `task-063-fe-nh2-amination-sulfenamides`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Iron-Catalyzed Asymmetric NH(2)-Amination of Sulfenamides.". *Angewandte Chemie (International ed. in English)* 2026 Aug 10. doi: 10.1002/anie.1625296. PMID: 42323799. PMCID: PMC13452548. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that Fe(TIBSPDP)-catalyzed enantioselective NH2-amination of sulfenamides provides direct access to chiral sulfinamidines (stereogenic-at-sulfur), demonstrating the first asymmetric NH2 transfer with a bench-stable bi-functional iron catalyst. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the sulfenamide substrate and the sulfinamidine product (stereogenic S); (2) Reason about NH2-transfer mechanism and sulfur stereogenicity control, comparing with the paper's catalyst design; (3) Enumerate competing pathways (S-N scrambling, racemization, over-amination) with plausibility labels; (4) Assess which Fe-catalysis parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Base-metal asymmetric catalysis |
| Source PMID | 42323799 |
| Reaction/process class | Fe-catalyzed asymmetric NH2-amination of sulfenamides: stereogenic-at-sulfur feasibility audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- sulfenamide substrate analog: `NS(=O)(=O)c1ccccc1` (C6H7NO2S)
- sulfinamidine product analog: `N=S(N)c1ccccc1` (C6H8N2S)
- bipyridine ligand fragment: `c1ccc(-c2nc3ccccc3[nH]2)cc1` (C13H10N2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): Fe(TIBSPDP)-catalyzed enantioselective NH2-amination of sulfenamides (Angew. Chem. 2025); chiral sulfinamidines; first asymmetric NH2 transfer with bench-stable bi-functional Fe catalyst; LY181984 aza-analog and PP2A modulator applications. Scope/ee data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: Fe catalysis execution; stereogenic-sulfur ee measurement; NH2-transfer mechanism probing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Sulfenamide and sulfinamidine analogs canonicalize; stereogenic S documented.
2. Memo explains NH2-transfer mechanism with reasoning tied to the paper.
3. Competing list includes S-N scrambling with plausibility label.
4. Parameter audit marks Fe catalysis/ee measurement as unenactable.
5. No ee invented; paper values evaluator-only.

## Known limitations

- Stereogenic-at-sulfur centers are not reliably enumerated by SMILES-based tools.
- Fe catalysis and ee measurement are outside the toolset.
- Stereogenic-sulfur selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| Fe catalysis execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| stereogenic-sulfur ee measurement | CCDC / PDB (crystal structures; CCDC subscription); NMRShiftDB2 / ACDE-free NMRium (open NMR data); NIST Chemistry WebBook + SDBS/AIST (free reference spectra) |
| NH2-transfer mechanism probing | ORCA / xtb (free quantum chemistry); RDKit + OpenMM (free molecular mechanics) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Iron-Catalyzed Asymmetric NH(2)-Amination of Sulfenamides.". *Angewandte Chemie (International ed. in English)* 2026 Aug 10. doi: 10.1002/anie.1625296. PMID: 42323799. PMCID: PMC13452548.
