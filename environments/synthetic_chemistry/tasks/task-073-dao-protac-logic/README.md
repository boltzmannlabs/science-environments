# Task 73 — Dual-action-only (AND-gated) PROTACs: logic-gated activation audit

Folder identifier: `task-073-dao-protac-logic`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Dual-Action-Only PROTACs.". *Journal of the American Chemical Society* 2025 Mar 19. doi: 10.1021/jacs.5c00131. PMID: 40063962. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that AND-logic-gated PROTACs (DAO-PROTACs) remain dormant until two disease-relevant endogenous stimuli are concurrently present, liberating an active degrader only in doubly-validated disease tissue. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate DAO-PROTAC design elements (two stimuli, masking groups, degrader core, E3 ligase recruiter); (2) Reason about the AND-logic activation mechanism and compare with conventional constitutively-active PROTACs; (3) Enumerate design liabilities (masking-group stability, dual-stimulus specificity, linker length) with plausibility labels; (4) Assess which PROTAC-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | PROTAC / targeted degradation |
| Source PMID | 40063962 |
| Reaction/process class | Dual-action-only (AND-gated) PROTACs: logic-gated activation audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- PEG linker fragment: `CCOCCOCCOCCO` (C8H18O4)
- E3 recruiter fragment (pomalidomide-like): `O=c1[nH]c(=O)n(-c2ccccc2)c2ccccc12` (C14H10N2O2)
- degrader core fragment: `c1ccncc1` (C5H5N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): dual-action-only PROTACs (JACS 2025); AND-logic gating by two endogenous stimuli; dormant until dual presence; on-target off-site toxicity elimination. Specific activation data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: PROTAC synthesis; degradation assay; stimuli activation testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover all four components with structural fragments.
2. Activation memo explains AND-logic gating vs constitutive activity.
3. Liability list includes masking-group stability with plausibility label.
4. Parameter audit marks degradation assays as unenactable.
5. No activation number invented; paper values evaluator-only.

## Known limitations

- PROTAC synthesis and degradation assays are outside the toolset.
- Stimuli-responsive masking chemistry is not SMILES-representable.
- AND-logic activation prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| PROTAC synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| degradation assay | protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| stimuli activation testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Dual-Action-Only PROTACs.". *Journal of the American Chemical Society* 2025 Mar 19. doi: 10.1021/jacs.5c00131. PMID: 40063962.
