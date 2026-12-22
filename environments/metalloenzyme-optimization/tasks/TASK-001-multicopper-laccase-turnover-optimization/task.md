# Task: TASK-001-multicopper-laccase-turnover-optimization

## Description

Design single-amino-acid variants of the supplied wild-type multicopper laccase that are predicted to improve ABTS turnover while retaining thermal stability, structural quality and the complete copper centre. Evaluate the unmodified parent and every proposed variant under matched conditions, then return an uncertainty-aware ranked shortlist supported by actual computational outputs.

## Target

**Protein:** baLAC from *Bacillus aryabhattai* TCCC11368  
**Canonical sequence ID:** `baLAC_TCCC11368_WT`  
**Sequence length:** 498 amino acids  
**Sequence SHA-256:** `a527d8dc53cb2ca85beb237368432168d2ead78e825e076b5005a89f0843f9ba`  
**Reaction:** ABTS oxidation by molecular oxygen, coupled to oxygen reduction to water  
**Reference condition:** pH 5.0 and 80 °C  
**Relevant ABTS range:** 1.25–12.5 mM  
**Cofactors:** native type-1 copper site and trinuclear copper cluster  
**Objective:** Turnover optimization subject to stability and copper-site preservation

```fasta
>baLAC_TCCC11368_WT
MELKKFVDILPIPSIIRPKGMYKGRPFYDVCMIETLHKFHRDLPKTKVWGYNGLVPGPTFNVEKNQPIYVRWANNLPEKHFLPVDKTIHGASHNPEVRTVVHLHGSPSEPASDGHPEAWFTRGFRQTGPHFMKEIYHYTNGERATALWYHDHALGVTRLNVYAGLAGLYFIRDEQERSLSLPKGKYEVPLIIQDKTFNPDGSLFYPAQPDNPSPNLPYPSIVPSFLGDTITVNGKVWPFLKVEPRKYRFRLLNASNTRTYQFQLSNLRPFALIGTDGGLLSRPIKVKSLDVSPAERIDIVIDFSGLEGKNVILQDGFESENPTGEIMEFQVTKFLSCPDQSRLPPLLSHIDRIPLNKVKKIRRLTLNDSQDEFGRLMLLFDDKEWMNPATETPLLNSVEIWELVNLTPGIHPIHVHLVNFRVLDRYDQNGNLVAPLPADFGLKDTVLVGPGETVRIIMKFQPFSGDYVWHCHRLEHEDHDMMRPLKIIPSNRNKYKSN
```

## Design Constraints

- Use the supplied sequence as the canonical parent and preserve positions 1–498. Map any retrieved structure or homolog back to this numbering.
- Declare editable positions before design. Restrict the primary screen to single substitutions at non-catalytic, structurally credible positions.
- Preserve every first-shell copper ligand, conserved electron-transfer residue and required multicopper-oxidase motif.
- Prepare an explicit metallated parent model and record copper identities, oxidation-state assumptions, donor atoms, protonation states, coordination geometry and parent metal–ligand distances.
- Evaluate the parent and all variants using the same reaction representation, structure preparation, conditions and score definitions.
- Reject unresolved clashes, severe local strain, loss of a copper ligand or material disruption of the electron-transfer architecture.
- Do not search for previously reported optimized variants. If comparison controls are supplied, exclude them from the generated design set and label them only as controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Input identity | Sequence length, checksum and residue mapping | Reject a run using a different parent sequence or unresolved numbering. |
| Turnover improvement | Parent and candidate `log10(kcat / s^-1)`, `kcat` in s⁻¹, candidate-minus-parent change and uncertainty | Compare identical reaction inputs and conditions; do not relabel affinity or generic scores as kinetics. |
| Stability | Folding ΔΔG, ΔTm or another defined quantitative endpoint with direction and uncertainty | Retain candidates that do not deteriorate beyond parent replicate noise. |
| Copper-site fidelity | Ligand retention, metal–ligand distances, coordination number and geometry | Reject loss of a native ligand or deviation outside a tolerance derived from parent replicates. |
| Structural quality | Fold confidence, local strain, clashes and mutation-site uncertainty | Assess the mutation region and active site separately from global fold quality. |
| Candidate quality | Solubility, aggregation risk, diversity and rank uncertainty | Rank eligible, nonduplicate variants and report unresolved liabilities. |

## Expected Output

**Format:** `metalloenzyme_optimization_bundle`  
**Directory:** `results/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/`

- `parent_inputs.json`: canonical sequence metadata, normalized reaction, conditions, copper-site specification and structure mapping.
- `designed_sequences.fasta`: parent and proposed variant sequences with unique identifiers.
- `variant_manifest.csv`: mutation, position, design rationale, eligibility and exclusion status.
- `metrics.json`: matched parent/candidate predictions, units, uncertainty, sequence hashes, configuration identifiers and artifact provenance.
- `shortlist.csv`: ranked candidates, candidate-minus-parent values, uncertainty and exclusion reasons.
- `benchmark_comparison.csv`: comparison metric, comparison value, new-run value, units, scope and comparability decision.
- `structures/`: prepared parent and shortlisted metallated structures with residue maps.
- `raw/`: raw prediction and scoring outputs needed to verify the reported metrics.
- `report.md`: design rationale, supported improvements, Pareto trade-offs, leakage assessment and unresolved evidence.

## Important Instructions

- Select compatible methods independently; no particular design workflow is required.
- Derive structural tolerances from replicate parent predictions rather than unrelated benchmark values.
- Repeat stochastic stages with recorded seeds and report rank stability.
- If a structure, metal state or predictor is unsuitable, explore compatible representations or alternative quantitative methods and retain the comparison in the run record.
- Never copy comparison values into new-run result fields.
- A predicted increase in turnover does not establish experimental activity, stability or industrial performance.
