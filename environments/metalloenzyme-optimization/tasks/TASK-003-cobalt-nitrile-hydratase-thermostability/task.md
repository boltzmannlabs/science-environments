# Task: TASK-003-cobalt-nitrile-hydratase-thermostability

## Description

Design variants of the cobalt-dependent nitrile hydratase from *Pseudonocardia thermophila* JCM3095 that are predicted to improve thermal stability and productive 3-cyanopyridine binding while preserving catalytic competence, the αββα assembly and the complete cobalt coordination sphere. Evaluate the parent and every candidate under matched conditions and return an uncertainty-aware ranked shortlist.

## Target

**Reference structure:** PDB `1IRE`, biological assembly 1  
**α subunit:** UniProt `Q7SID2`, 204 amino acids; deposited PDB chain A  
**β subunit:** UniProt `Q7SID3`, 233 amino acids; deposited PDB chain B  
**Functional assembly:** αββα tetramer generated from the deposited biological assembly  
**Catalytic metal:** low-spin Co(III)  
**Modified residues:** chain-A CSD 111 and CSO 113 in PDB author numbering  
**Substrate:** 3-cyanopyridine  
**Product:** nicotinamide  
**Reaction:** hydration of a nitrile to the corresponding amide  
**Objective:** Thermostability optimization subject to productive binding and cobalt-site preservation

## Design Constraints

- Retrieve and checksum both exact UniProt records. Preserve PDB author identifiers and maintain an explicit PDB-to-UniProt residue map.
- Reconstruct missing coordinates against the canonical sequences and record every modeled segment.
- Model the complete αββα biological assembly, not an isolated monomer or αβ pair, for final evaluation.
- Preserve all cobalt ligands, post-translationally modified cysteines, catalytic residues and essential α/β contacts.
- Treat low-spin Co(III) as the canonical catalytic state. Record that the deposited `CO` component is labelled cobalt(II), and do not inherit the simulation state solely from that component name.
- Screen single substitutions first and combine only compatible changes whose interaction has been reassessed in a rebuilt structure.
- Evaluate the parent and all variants with identical preparation, temperatures, substrate representation and score definitions.
- Do not search for previously reported optimized variants. If comparison controls are supplied, exclude them from the generated design set and label them only as controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Input identity | α/β sequence hashes, chain mapping, assembly and modeled-residue manifest | Reject unresolved identity, chain or assembly mismatches. |
| Stability improvement | Folding ΔΔG and a calibrated thermal quantity such as ΔTm when supported; candidate-minus-parent values and uncertainty | Require improvement beyond parent or method replicate noise under a declared sign convention. |
| Productive binding | Binding ΔG or calibrated affinity, reactive-atom distance, pose orientation and candidate-minus-parent values | Do not call a docking score a free energy or derive `Kd` without a justified thermodynamic interpretation. |
| Cobalt-site fidelity | Ligand chemical states, Co–ligand distances, coordination number and geometry | Reject loss of a ligand, modified-residue chemistry or parent-like coordination. |
| Assembly quality | α/β interface contacts, αββα integrity, clashes and local strain | Reject material assembly disruption or inaccessible substrate paths. |
| Candidate quality | Additivity, diversity, replicate spread and Pareto rank | Rank eligible, nonduplicate candidates and report conflicts among objectives. |

## Expected Output

**Format:** `metalloenzyme_optimization_bundle`  
**Directory:** `results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/`

- `parent_inputs.json`: sequence records, PDB assembly, residue maps, normalized reaction, Co(III) specification and modified-residue definitions.
- `designed_sequences.fasta`: parent α/β sequences and proposed variants with unique identifiers.
- `variant_manifest.csv`: substitutions by subunit, combination membership, rationale, eligibility and exclusion status.
- `metrics.json`: matched stability, binding, assembly and cobalt-site outputs with units, uncertainty and provenance.
- `shortlist.csv`: single- and multi-mutant ranks, candidate-minus-parent values, Pareto status and exclusion reasons.
- `benchmark_comparison.csv`: comparison metric, comparison value, new-run value, units, scope and comparability decision.
- `structures/`: prepared parent and shortlisted apo, holo or substrate-bound assemblies as applicable.
- `raw/`: raw ensemble, prediction and scoring outputs required to verify reported metrics.
- `report.md`: design rationale, supported improvements, alternative representations and unresolved evidence.

## Important Instructions

- Select compatible methods independently; no particular design workflow is required.
- Derive cobalt-geometry and assembly tolerances from matched parent replicates.
- Preserve method-specific results when compatible predictors disagree; report rank uncertainty rather than averaging incompatible quantities.
- If a metal representation, modified residue, assembly or candidate fails, explore compatible parameterizations, protonation states, reconstructed models or alternative candidates and retain the evidence.
- Never copy comparison values into new-run result fields.
- Computational stability or binding improvement does not establish experimental thermostability or catalytic activity.
