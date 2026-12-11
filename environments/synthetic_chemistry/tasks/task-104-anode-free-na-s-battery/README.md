# Task 104 — High-voltage anode-free sodium-sulfur batteries: voltage and sodium-economy audit

Folder identifier: `task-104-anode-free-na-s-battery`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"High-voltage anode-free sodium-sulfur batteries.". *Nature* 2026 Jan. doi: 10.1038/s41586-025-09867-2. PMID: 41501193. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that high-voltage anode-free sodium-sulfur batteries overcome the low discharge voltages and excessive sodium inventory of room-temperature Na-S batteries through electrolyte and interface engineering, offering a sustainable energy-storage alternative to lithium systems. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the Na-S battery limitations (low discharge voltage, excessive Na inventory, polysulfide shuttle); (2) Trace the high-voltage anode-free design (electrolyte formulation, Na-plating control, S cathode architecture) and compare with the paper's performance; (3) Enumerate design liabilities (Na Coulombic efficiency, electrolyte compatibility, dendrite control) with plausibility labels; (4) Assess which battery-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Sodium batteries / anode-free |
| Source PMID | 41501193 |
| Reaction/process class | High-voltage anode-free sodium-sulfur batteries: voltage and sodium-economy audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- sulfur fragment: `S=S` (S2)
- sodium: `[Na+]` (Na+)
- electrolyte fragment (diglyme analog): `CCOCCOCCOCC` (C8H18O3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): high-voltage anode-free sodium-sulfur batteries (Nature 2026); room-temperature Na-S; low discharge voltage and excessive Na limitations; electrolyte and interface engineering. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: battery assembly; cell cycling; electrolyte testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Na-S limitations documented (voltage, Na excess, shuttle).
2. Design memo explains anode-free high-voltage strategy.
3. Liability list includes Na Coulombic efficiency with plausibility label.
4. Parameter audit marks cell testing as unenactable.
5. No voltage/cycling number invented; paper values evaluator-only.

## Known limitations

- Battery assembly and cycling are outside the toolset.
- S8 and polysulfide chemistry is not fully SMILES-representable.
- Voltage/Coulombic-efficiency prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| battery assembly | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| cell cycling | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| electrolyte testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"High-voltage anode-free sodium-sulfur batteries.". *Nature* 2026 Jan. doi: 10.1038/s41586-025-09867-2. PMID: 41501193.
