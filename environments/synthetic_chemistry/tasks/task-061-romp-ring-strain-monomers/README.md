# Task 61 — Strain-driven ring-opening metathesis polymerization: monomer-strain selection audit

Folder identifier: `task-061-romp-ring-strain-monomers`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Strain-Driven Ring-Opening Metathesis Polymerization.". *Chemical reviews* 2026 Apr 8. doi: 10.1021/acs.chemrev.5c00974. PMID: 41885231. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that ring strain is the governing thermodynamic driver of ROMP polymerizability, with tabulated ΔH/ΔS comparisons across monomer classes (cyclopropenes, cyclobutenes, cyclopentenes, norbornenes) enabling rational monomer selection and design. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of representative monomers across strain classes (norbornene, cyclooctene, cyclopropene, cyclobutene); (2) Rank the monomer classes by ring strain and connect ΔH/ΔS reasoning to polymerizability using the review's framework; (3) Enumerate ROMP liabilities (depropagation, catalyst sensitivity, monomer synthesis cost) with plausibility labels; (4) Assess which polymer-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Polymer chemistry / ROMP |
| Source PMID | 41885231 |
| Reaction/process class | Strain-driven ring-opening metathesis polymerization: monomer-strain selection audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- norbornene: `C1=CC2CCC1C2` (C7H10)
- cyclooctene: `C1=CCCCCCC1` (C8H14)
- cyclopropene: `C1=CC1` (C3H4)
- cyclobutene: `C1=CCC1` (C4H6)
- Grubbs catalyst fragment (Ru carbene): `CC(C)=[C](C(C)C)[Ru]([Cl])([Cl])[PH](c1ccccc1)(c1ccccc1)c1ccccc1` (C25H29Cl2PRu)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): strain-driven ROMP (Chem. Rev. 2025); ring-strain thermodynamics (ΔH, ΔS) governs polymerizability; monomer classes compared (cyclopropenes, cyclobutenes, cyclopentenes, norbornenes); computational monomer-design tools discussed. Tabulated strain values held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: ROMP execution; ring-strain quantification; polymer molecular-weight control. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Monomer classes canonicalize; strain ordering (cyclopropene > cyclobutene > norbornene > cyclooctene) documented.
2. Memo connects ΔH/ΔS to polymerizability with reasoning.
3. Liability list includes depropagation and catalyst sensitivity with plausibility labels.
4. Parameter audit marks ROMP execution as unenactable.
5. No strain-energy number invented; review values evaluator-only.

## Known limitations

- ROMP execution and catalyst screening are outside the toolset.
- Polymer molecular-weight control is not SMILES-representable.
- Strain-energy/ΔH/ΔS values are not computable with current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| ROMP execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| ring-strain quantification | ORCA / xtb (free quantum chemistry); RDKit + OpenMM (free molecular mechanics) |
| polymer molecular-weight control | Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Strain-Driven Ring-Opening Metathesis Polymerization.". *Chemical reviews* 2026 Apr 8. doi: 10.1021/acs.chemrev.5c00974. PMID: 41885231.
