# Metalloenzyme Optimization Environment

## Mission

Optimize an existing metalloenzyme while preserving a chemically credible catalytic mechanism, parent-fold integrity, and an appropriate metal coordination sphere. Produce a ranked computational shortlist for experimental testing—not a claim of improved activity.

This environment is for optimization of an existing enzyme. De novo scaffold generation belongs in a separate environment.

## Agent operating rule

Work adaptively from the available evidence. A failed or unavailable calculation is a routing signal, not the end of the workflow.

When a method fails or is unavailable:

1. record what was attempted, the error, and affected candidates;
2. decide whether the cause is chemical, structural, numerical, or infrastructural;
3. retry with scientifically justified settings or a compatible implementation;
4. use a suitable lower-cost method when it can answer the narrower question;
5. return weak candidates to the relevant design stage;
6. continue unaffected candidates and independent analyses;
7. mark conclusions whose support remains incomplete.

Never invent structures, parameters, energies, provenance, or experimental outcomes. Use uncertainty labels and explain what evidence is missing.

## Required inputs

Provide as much of the following as is available:

- parent FASTA and/or PDB or mmCIF;
- substrate and product SMILES with stereochemistry;
- metal identity, expected oxidation state, and coordination geometry;
- cofactors and catalytic waters;
- known catalytic and metal-binding residues;
- EC number or reaction description;
- desired optimization objective and constraints;
- assay conditions when known;
- permitted mutation region and excluded residues;
- available experimental, mechanistic, and structural references.

Missing inputs are investigated from authoritative sources or represented as explicit alternatives. Important uncertainties become branches to compare.

## Persistent records

Maintain these linked records throughout the run:

- `task.md`: objective, parent enzyme, scientific question, and success definition;
- `config.yaml`: methods, thresholds, resources, and mutation constraints;
- `reaction.json`: mapped reaction, chemical states, mechanism candidates, and metal specification;
- `structure_manifest.json`: source structure, preparation choices, identifier mappings, and modeled regions;
- `run.json`: canonical run ID, campaign label, inputs, configuration, tool versions, and status;
- `result.json`: candidate-level metrics, uncertainty, and final ranking;
- `REPORT.md`: scientific interpretation, limitations, and experimental recommendations.

Use repository-relative paths. Preserve original source artifacts separately from prepared inputs and generated outputs.

## End-to-end workflow

### 1. Define the optimization problem

- Identify the parent enzyme and establish a reproducible wild-type baseline.
- Define the primary objective: catalytic efficiency, selectivity, binding, stability, expression, pH behavior, or coordination robustness.
- Define secondary objectives and constraints.
- Specify residues that are fixed, mutable, or protected.
- Choose comparison conditions shared by parent and variants.

Output: task definition, baseline plan, mutation policy, and measurable objectives.

### 2. Normalize reaction and metal chemistry

- Canonicalize substrate and product structures.
- Atom-map and balance the reaction; fix reaction direction.
- Derive the net bond changes.
- Record metal identity, oxidation state alternatives, spin alternatives, donor atoms, coordination number, and geometry.
- Enumerate plausible protonation, tautomeric, water, and cofactor states.
- Classify the chemistry as non-redox, metal-redox, radical, or uncertain.

If mapping or balancing is ambiguous, retain chemically plausible mappings and resolve them using mechanism, structure, and quantum evidence.

Output: reaction-and-metal specification with explicit alternatives.

### 3. Establish candidate mechanisms

- Search curated mechanism resources and primary literature.
- Generate chemically balanced elementary steps when rule-based inference is applicable.
- Enumerate intermediates, catalytic residues, proton transfers, metal roles, and likely rate-determining steps.
- For redox or radical chemistry, construct pathways from literature and electronic-structure calculations.
- Rank mechanisms by chemical plausibility and compatibility with the parent active site.

Conflicting mechanisms remain parallel hypotheses until calculations or experiments distinguish them.

Output: ranked mechanisms and the states that later stages must model.

### 4. Prepare the parent structure

- Prefer an appropriate experimental structure; otherwise predict the structure from sequence.
- Preserve chain IDs and residue numbering and record every mapping.
- Resolve missing atoms, residues, alternate locations, cofactors, ligands, and crystallographic waters.
- Assign protonation states and histidine tautomers using the local metal environment.
- Place or refine the metal with explicit coordination geometry.
- Prepare apo, holo, substrate-bound, and relevant catalytic-state models as needed.

Compare multiple preparations when protonation, metal placement, or loop conformation is uncertain.

Output: prepared parent ensemble and structure manifest.

### 5. Build catalytic-state ensembles

- Identify the active pocket and access channels.
- Dock substrate, key intermediates, transition-state analogues or restraints, and product.
- Apply mechanism-derived geometric restraints during sampling where justified.
- Generate local backbone, side-chain, ligand, water, and metal-site ensembles.
- Measure near-attack geometry, catalytic-water placement, metal coordination, hydrogen bonds, steric clashes, and preorganization.

Do not rely on one pose. If docking is unstable, seed from homologues, experimental ligands, restrained placement, inverse rotamers, or QM-derived geometries.

Output: catalytic-state ensembles and per-state geometry metrics.

### 6. Create a quantum reference

- Build a theozyme or cluster model around the proposed catalytic event.
- Include the metal, first-shell ligands, substrate, catalytic water, acid/base groups, and essential second-shell interactions.
- Optimize reactant, transition-state, intermediate, and product structures.
- Confirm transition states by frequencies and reaction-path analysis when feasible.
- Compare relevant protonation, spin, coordination, and mechanistic alternatives.
- Record method, basis, solvation, charge, multiplicity, constraints, and model boundaries.

If the preferred method is impractical, explore smaller clusters, reduced basis sets, alternative engines, constrained scans, semiempirical screening, or literature-derived reference geometries. Match the strength of conclusions to the method used.

Output: scaffold-independent catalytic geometry, relative energies, and uncertainty.

### 7. Propose variants

- Protect essential first-shell ligands unless changing them is an explicit objective.
- Prioritize second-shell residues, substrate-recognition positions, access-channel residues, and stability-supporting positions.
- Use sequence design conditioned on the metal, ligand, catalytic waters, and functional geometry.
- Include rational mutations and conservative controls alongside generated variants.
- Reject obvious disruptions to fold, metal site, catalytic residues, or required oligomeric interfaces.

Output: diverse variant library with mutation rationale.

### 8. Screen variant structures and ensembles

- Predict each variant in relevant apo and holo states.
- Re-place or refine the metal for every proposed sequence; do not copy the parent site blindly.
- Regenerate ligand and active-site ensembles.
- Compare every metric with the matched parent ensemble.
- Evaluate fold confidence, local strain, metal-site fidelity, catalytic geometry, near-attack fraction, recognition contacts, and preorganization.
- Cluster similar candidates and retain mechanistic diversity.

Weak coordination routes to metal-site redesign. Weak binding routes to recognition engineering. Poor catalytic geometry routes to second-shell redesign.

Output: filtered, clustered candidates with comparative metrics.

### 9. Parameterize and simulate the metallated complex

Choose the model according to the chemistry:

- bonded model for a stable coordination sphere;
- nonbonded 12-6 or 12-6-4 model for exchange or coordination-number changes;
- polarizable, QM/MM, or other specialist model when fixed-charge models are inadequate.

Then:

- derive and validate metal-site parameters;
- solvate, neutralize, minimize, and heat gradually;
- simulate the parent and variants under matched conditions and replicates;
- monitor metal–ligand distances, coordination number, geometry, catalytic water, substrate pose, near-attack fraction, and active-site RMSD;
- use enhanced sampling for slow recognition or conformational changes when needed.

If coordination is lost, examine protonation, water occupancy, starting geometry, force-field choice, restraints, and mutation effects before choosing a new parameterization or redesign route.

Output: trajectories, stability evidence, comparative interaction analysis, and refined candidates.

### 10. Evaluate reaction energetics

- Start from representative equilibrated catalytic conformations.
- Calculate activation profiles using QM/MM, ML/MM, cluster refinement, or a justified combination.
- Compare parent and variants using the same reaction coordinate and level of theory.
- Examine competing mechanisms, protonation states, and spin surfaces when relevant.
- Report electronic barriers separately from free-energy barriers.
- Treat incomplete sampling and method sensitivity as uncertainty in ranking.

If a full profile is too expensive, prioritize candidates with staged calculations, umbrella windows around critical regions, constrained scans, or calibrated lower-cost models, then apply higher-level methods to the leading and contradictory cases.

Output: comparative barriers, pathway evidence, and uncertainty estimates.

### 11. Rank and iterate

Use multi-objective ranking rather than one combined score. At minimum compare:

- metal-site fidelity;
- catalytic-geometry retention;
- near-attack population;
- transition-state or barrier evidence;
- substrate recognition and selectivity;
- fold and local stability;
- uncertainty and evidence completeness;
- sequence diversity and experimental value.

Maintain a Pareto front. Route each weakness to the stage capable of improving it, rerun only affected downstream stages, and preserve earlier evidence for comparison.

Output: ranked variants, rejected candidates with reasons, and the next design cycle.

## Acceptance criteria as routing signals

Keep numerical criteria in one versioned configuration file. Define them for the specific system rather than copying benchmark numbers from unrelated studies.

Useful criteria include:

- metal–ligand distance deviation;
- coordination-geometry score;
- active-site or catalytic-atom RMSD;
- retained near-attack fraction;
- catalytic-water occupancy;
- preorganization score;
- parent-relative stability;
- barrier ceiling or parent-relative barrier change;
- replicate consistency.

Failure of a criterion determines the next investigation, fallback, or redesign route. It does not erase other valid evidence or prevent independent candidates from advancing.

## Controls and comparison policy

Include:

- the parent enzyme under every major protocol;
- replicate simulations;
- known active or inactive variants when available;
- conservative or neutral mutation controls;
- apo/holo and substrate-free comparisons when relevant;
- method sensitivity checks for decisive calculations.

Use matched preparation, sampling, and scoring conditions. Rank parent-relative changes with uncertainty rather than raw scores from unrelated protocols.

## Interoperability

Use schema-checked handoffs:

- SMILES or SDF for small molecules;
- FASTA for sequences;
- PDB or mmCIF with preserved identifiers for structures;
- XYZ for quantum clusters;
- YAML or JSON for tasks, configurations, restraints, motifs, and manifests;
- standard topology and coordinate files for simulations;
- trajectories, energy tables, and machine-readable metrics for results.

Each stage records its consumed inputs and emitted outputs. Conversion must preserve atom names, residue mappings, stereochemistry, charge, multiplicity, and metal coordination.

## Provenance and licensing

Record available tool versions, checkpoints, parameters, environment files, input hashes, source references, and transformations. Clearly identify information that was unavailable without inventing placeholder provenance.

Check licenses before using software, weights, databases, or redistributed artifacts. A license limitation redirects the workflow to a permitted alternative.

## Final deliverable

The final report must contain:

- parent baseline and optimization objective;
- reaction, metal state, and mechanism hypotheses;
- structure and preparation summary;
- methods and adaptive routes used;
- candidate comparison table with uncertainty;
- Pareto-ranked shortlist;
- reasons for rejecting or recycling candidates;
- unresolved scientific questions;
- experimentally testable hypotheses;
- suggested constructs, controls, and assay conditions;
- complete links to run inputs, configurations, and results.

The final language must distinguish computational predictions from experimental evidence. The workflow succeeds when it produces a traceable, scientifically justified decision set—even when some candidates fail or some questions remain unresolved.
