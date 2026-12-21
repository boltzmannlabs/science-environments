# Task 50 — Organocatalytic microfluidic double-layer capacitors: device-architecture reasoning audit

Folder identifier: `task-050-microfluidic-dl-capacitors`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Organocatalytic Microfluidic Double-Layer Capacitors.". *Angewandte Chemie (International ed. in English)* 2025 Nov 3. doi: 10.1002/anie.202517078. PMID: 40977072. PMCID: PMC12582001. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that organocatalytic functionalization of microfluidic channels enables double-layer capacitor architectures with improved capacitance and ion transport, integrating catalysis and energy storage in one microfluidic device. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the channel-surface functional groups and electrolyte ions; (2) Reason about how surface functionalization affects double-layer capacitance and ion transport, comparing with the paper's device results; (3) Enumerate device liabilities (leakage, channel clogging, electrolyte compatibility) with plausibility labels; (4) Assess which device-fabrication parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Materials / energy storage devices |
| Source PMID | 40977072 |
| Reaction/process class | Organocatalytic microfluidic double-layer capacitors: device-architecture reasoning audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- carboxylate-terminated monolayer analog: `CCCCCCC(=O)O` (C7H14O2)
- TEABF4 electrolyte analog: `CCCC[N+](CCCC)(CCCC)CCCC.F[B-](F)(F)F` (C16H36BF4N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): organocatalytic microfluidic double-layer capacitors (Angew. Chem. 2025); surface functionalization for ion transport; integrated catalysis + energy storage. Exact capacitance data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: microfluidic device fabrication; electrochemical characterization; surface functionalization execution. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Functional group and electrolyte analog canonicalize.
2. Memo links surface functionalization to double-layer capacitance with reasoning.
3. Liability list includes clogging and leakage with plausibility labels.
4. Parameter audit marks device fabrication as unenactable.
5. No capacitance number invented; paper values evaluator-only.

## Known limitations

- Device fabrication and electrochemical testing are outside the toolset.
- Surface-monolayer structures are not fully SMILES-representable.
- Capacitance prediction is not supported by current tools.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| microfluidic device fabrication | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| electrochemical characterization | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI; Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |
| surface functionalization execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Organocatalytic Microfluidic Double-Layer Capacitors.". *Angewandte Chemie (International ed. in English)* 2025 Nov 3. doi: 10.1002/anie.202517078. PMID: 40977072. PMCID: PMC12582001.
