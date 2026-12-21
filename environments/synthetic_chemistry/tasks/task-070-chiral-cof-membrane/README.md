# Task 70 — Chiral COF membrane for enantioselective amino acid separation: pore-chirality audit

Folder identifier: `task-070-chiral-cof-membrane`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"A Chiral COFs Membrane for Enantioselective Amino Acid Separation.". *Angewandte Chemie (International ed. in English)* 2025 Jan 27. doi: 10.1002/anie.202417088. PMID: 39575974. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that incorporating chiral centers (L-phenylalanine methyl ester) into COF ligands creates uniformly chiral nanochannels that enable enantioseparation of amino acids. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of the chiral ligand component (L-phenylalanine methyl ester) and the COF linker analog; (2) Reason about how pore chirality translates to enantioselectivity, comparing with the paper's separation results; (3) Enumerate separation liabilities (enantioselectivity loss, flux-selectivity trade-off, membrane fouling) with plausibility labels; (4) Assess which COF-membrane parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | COF / chiral separation |
| Source PMID | 39575974 |
| Reaction/process class | Chiral COF membrane for enantioselective amino acid separation: pore-chirality audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- L-phenylalanine methyl ester: `COC(=O)[C@@H](N)Cc1ccccc1` (C10H13NO2)
- COF linker analog (aldehyde): `O=Cc1ccc(C=O)cc1` (C8H6O2)
- D-phenylalanine: `COC(=O)[C@H](N)Cc1ccccc1` (C10H13NO2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): homochiral COF nanochannel membrane (Angew. Chem. 2025); L-phenylalanine methyl ester chiral centers in organic ligand; enantioseparation of chiral amino acids; ordered pores. Specific separation data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: COF membrane fabrication; separation testing; pore characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Chiral ligand canonicalizes; stereochemistry documented.
2. Memo explains pore-chirality-to-enantioselectivity logic.
3. Liability list includes enantioselectivity loss and flux trade-off.
4. Parameter audit marks membrane fabrication/testing as unenactable.
5. No separation number invented; paper values evaluator-only.

## Known limitations

- COF membrane fabrication and separation testing are outside the toolset.
- COF pore structures are not SMILES-representable.
- Enantioselectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| COF membrane fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents); NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| separation testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| pore characterization | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"A Chiral COFs Membrane for Enantioselective Amino Acid Separation.". *Angewandte Chemie (International ed. in English)* 2025 Jan 27. doi: 10.1002/anie.202417088. PMID: 39575974.
