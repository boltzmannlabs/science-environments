# Task 79 — Ionic-liquid gating of enol-keto tautomerism: single-molecule control audit

Folder identifier: `task-079-ionic-liquid-tautomer-gating`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Ionic Liquid Gating Enol-Keto Tautomerism.". *Journal of the American Chemical Society* 2026 Mar 11. doi: 10.1021/jacs.5c21927. PMID: 41746337. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that beta-diketone derivatives existing dominantly in the enol form can be gated to the keto form (and vice versa) by ionic-liquid environment at the single-molecular level, enabling reliable manipulation of tautomeric state. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the beta-diketone tautomeric system (keto vs enol forms) and the gating mechanism; (2) Reason about how ionic-liquid environment (H-bonding, polarity) shifts the tautomeric equilibrium; (3) Enumerate control liabilities (equilibrium incompleteness, reversibility, ionic-liquid specificity) with plausibility labels; (4) Assess which tautomeric-control parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Tautomerism / ionic liquids |
| Source PMID | 41746337 |
| Reaction/process class | Ionic-liquid gating of enol-keto tautomerism: single-molecule control audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- beta-diketone (keto): `CC(=O)CC(C)=O` (C5H8O2)
- enol form: `CC(=O)C=C(C)O` (C5H8O2)
- ionic liquid analog: `C[N+](C)(C)C.[Cl-]` (C4H12ClN)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): ionic-liquid gating enol-keto tautomerism (JACS 2026); beta-diketone enol-dominant; single-molecular control; charge-transport relevance. Specific equilibrium data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: single-molecule measurement; tautomeric equilibrium analysis; charge-transport measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Tautomeric system documented with both keto and enol forms.
2. Gating memo explains ionic-liquid-to-equilibrium logic.
3. Liability list includes reversibility with plausibility label.
4. Parameter audit marks NMR/single-molecule measurement as unenactable.
5. No equilibrium number invented; paper values evaluator-only.

## Known limitations

- Single-molecule/ionic-liquid measurement is outside the toolset.
- Tautomeric equilibrium in ionic liquids is not predicted by current tools.
- Single-molecular charge-transport modeling is not supported.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| single-molecule measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| tautomeric equilibrium analysis | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| charge-transport measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Ionic Liquid Gating Enol-Keto Tautomerism.". *Journal of the American Chemical Society* 2026 Mar 11. doi: 10.1021/jacs.5c21927. PMID: 41746337.
