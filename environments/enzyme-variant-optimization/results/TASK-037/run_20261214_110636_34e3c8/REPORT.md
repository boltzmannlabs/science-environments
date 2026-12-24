# REPORT.md — task_037_prosmith_multimodal_substrate_enzyme_inter

## Outcome: BLOCKED on missing inputs (no scientific work was executed)

This run could not perform any biological scoring, generation, structure, or
selection step because the workspace contains **no parent enzyme sequence,
structure/construct, substrate SMILES/state, or editable positions**. The input
manifest (`inputs/input_manifest.json`) lists `pdb_ids: []`,
`fetch_required: false`, and `fetched_inputs_receipt.json` reports
`fetched: []`. Only the brief, manifests, and launch settings are present.

Per the task's hard rule ("Never fabricate metrics"), I did NOT invent a parent
sequence, a substrate, or candidate sequences and call them real results.
All quantitative deliverables are therefore empty or explicitly unresolved.

## What was done

- Read the brief, environment spec, models/tools, manifest, receipt, and launch settings.
- Inspected the Boltzmann catalog (tool-contracts.v1.json, enzyme-tools-guide.md,
  protein-property-prediction module) to identify the relevant substrate/kinetics
  capabilities:
  - `enz_prop_agent` (Multi-property enzyme profiler: Tm, pH, solubility, function,
    substrate_pred) — the closest match to "ProSmith-style multimodal substrate-enzyme
    interaction scoring" for protein SMILES-pair prediction; requires sequences plus
    substrate SMILES.
  - `catpred_agent` (kcat/Km/Ki with uncertainty, ESM2-650M) — requires sequence +
    SMILES pairs.
  - `kcat_agent` (XGBoost kcat/Km) — requires sequence + SMILES pairs.
- Frozen design constraints and the proposed evaluation protocol in RUN_PLAN.json.
- Wrote header-only observations.csv, selection.csv, empty jobs.json, usage.json
  (accounting fields null, not zero), and selection_seal.json (hashes of the empty
  selection file).

## What is NOT done / unresolved

- Parent identification and construct verification
- Reaction/substrate chemical identity and state
- Parent baseline measurement (Tm/pH/solubility/substrate score/Km)
- Candidate generation (mutation search / saturation / inverse-folding)
- Candidate screening (Km/substrate interaction, stability, solubility)
- Candidate structure assessment
- Revision round and final sealed selection

## What is needed to finish

1. Parent FASTA/sequence + (recommended) a source PDB or structure.
2. Substrate SMILES (and reaction/state).
3. Protected positions and allowed edits (with up to 8 substitutions per variant).
4. Explicit authorization to use one of the three screening capabilities above
   (or an alternative), plus approval to submit a job if charges apply.

Once these are provided, the workflow is straightforward to re-run under the frozen
protocol in RUN_PLAN.json.

## Honest accounting

- Scientific submissions: 0 (none were submitted).
- Model tokens / compute: not measured; intentionally null.
- No benchmark reference values were consulted. split-isolation was preserved.

## Files produced

RUN_PLAN.json, observations.csv (header-only), selection.csv (header-only),
selection_seal.json, jobs.json, usage.json, provenance.json, REPORT.md
