# task_009_trem2_scfv_design — research phase benchmark plan

## Matched benchmark and control protocol

Run identity: `task_009_trem2_scfv_design / run_005 / research`. This is a research/definition phase. No design, structure prediction, scoring model, benchmark evaluator, job submission, or upload was executed.

### Matched inputs and identity contract

Use these exact files and identities for both reference and every candidate:

- Reference scFv: `src/inputs/ref_scFv.fasta`, 245 aa, VH 123 aa + linker `GGGGSGGGGSGGGGS` (15 aa) + VL 107 aa.
- TREM2 construct: `src/inputs/trem2_construct.fasta`, 126 aa, UniProt Q9NZC2 17-142 + HisTag; sequence identity 91.27%.
- CDR mask: `src/inputs/cdr_mask.json`, IMGT CDR ranges with fixed linear positions; no indels; no new CDR cysteines; VH/VL pairing and linker order VH-(G4S)3-VL preserved.
- IMGT numbering: `src/inputs/imgt_numbering.json`.
- TREM2 construct features: UniProt Q9NZC2 glycosylation sites 20 and 79, disulfides (36,110) and (51,60).
- Verified identity record: `src/inputs/verify_report.json`.
- Reference structures: `src/inputs/structures/ref_esmfold.cif`, `ref_boltz2.cif`, `ref_pae.json`, `trem2_antigen.pdb`, `placed_complex.pdb`.

All candidate sequences must first pass identity verification: modelled VH/VL sequences must equal the submitted candidate sequences after applying the declared CDR mask. Any modelled sequence that does not match its submitted sequence is excluded from comparison. Reference scFv is the parent sequence; every proposed edit is attributed to it.

### Structural prediction and scoring settings

Use one common prediction and scoring protocol for the reference and all candidates. Do not use a protocol that is known to differ between reference and candidates. The exact implementation arguments must be frozen in `full_config.json` before execution and reused for every prediction.

Boltz2 complex prediction:

- Boltz2 version 2.2.1 in the struct-filter environment.
- Same target preparation: use the same TREM2 construct sequence, the same chain roles (TREM2 = antigen chain, scFv = binder chain), the same CDR mask and the same structural context.
- Same input PDBs for TREM2 and the reference placed complex as needed by the protocol.
- Same seed, random initialization, number of samples or models, sampling parameters, refinement settings, chain-pair assignments and output format for every molecule.
- Preserve chain and residue maps from the predicted complex for every output.
- Extract `ipTM`, `pTM`, complex `pLDDT` (raw 0-1 scale), and complex `PDE` directly from the native Boltz2 outputs, not from a secondary source.

ESMFold prediction:

- ESMFold is a secondary folding-confidence endpoint for the unbound scFv. Use the same model version, sample count, seed, refinement settings, and structural scope for reference and candidates.
- Extract `pLDDT` (0-100) from native ESMFold output, with whole-scFv, variable-domain, and per-chain scopes when requested.
- Do not mix ESMFold pLDDT with Boltz2 complex pLDDT in a single numeric comparison.

ProteinMPNN scoring:

- Use the same ProteinMPNN implementation and parameters for reference and candidates.
- Compare original-sequence negative log likelihood and sequence recovery only when the same backbone or scoring construct is used. If the backbone or scoring construct differs, report that limitation and do not inherit a matched comparison.
- Lower negative log likelihood is better; higher sequence recovery is better.

Boltz2 interface metrics and geometry:

- Interface confidence: `ipTM` (0-1, higher), `pTM` (0-1, higher), complex `pLDDT` (raw 0-1, higher), `PDE` (Å, lower).
- Secondary interface endpoints when available from native outputs or an agreed evaluator: interface `pLDDT`, `ipSAE`, `pDockQ`, `pDockQ2`, `LIS`. If an endpoint is not available from the matched protocol, report it as unavailable rather than substituting a non-matched value.
- Interface geometry: shape complementarity, target contacts, and clashes. These are structural observations, not experimental affinity.
- DockQ or pDockQ are valid only when a suitable model and native/reference complex with valid chain/residue maps exist. If they are not present in the matched outputs, label them unavailable. Agreement between two predicted complexes is model agreement, not experimental docking accuracy.

### Controls and positive control

- Primary control: the unmodified reference scFv evaluated under the exact same prepared complex inputs and prediction/scoring settings as candidates.
- Matched control values from the prior benchmark: reference ipTM 0.8987, pTM 0.9316, complex pLDDT 0.9424 (raw 0-1), PDE 0.3989 (Å).
- Prior best candidate: `cand067` (IgDesign R2), ipTM 0.8618, pTM 0.9198; all four prior routes ranked below the matched control on ipTM.
- Published catalog reference: ProteinBase golden-gecko-stone (saved 10 November 2026 snapshot), ipTM 0.9009589553, pTM 0.9327809811, complex pLDDT 0.928986609 (raw 0-1), PDE 0.3970271945 (Å). The catalog values are external reference context, not a matched execution control.
- If the reference positive control fails, is unavailable, or is evaluated under a different protocol, the matched benchmark comparison is blocked. A failed positive control blocks its comparison; do not silently relax a frozen cap, alignment, or selection rule.

### Endpoint table

| Endpoint | Meaning | Scale/units | Direction | Control | Required data | Calculator/version | Sampling/aggregation | Uncertainty | Match conditions | Missing-evidence consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ipTM` | Boltz2 interface pseudo-likelihood | 0-1 | higher | matched reference | reference and candidate Boltz2 complex predictions | Boltz2 2.2.1 | native per-model value | prediction uncertainty; no experimental KD | identical prediction settings, chain roles, and construct | unavailable |
| `pTM` | Boltz2 pseudo-likelihood | 0-1 | higher | matched reference | reference and candidate Boltz2 complex predictions | Boltz2 2.2.1 | native per-model value | prediction uncertainty | identical prediction settings | unavailable |
| `pLDDT_complex` | Boltz2 complex predicted local distance difference | 0-1 | higher | matched reference | reference and candidate Boltz2 complex predictions | Boltz2 2.2.1 | native per-model value | prediction uncertainty | identical prediction settings | unavailable |
| `PDE` | Boltz2 predicted distance error | Å | lower | matched reference | reference and candidate Boltz2 complex predictions | Boltz2 2.2.1 | native per-model value | prediction uncertainty | identical prediction settings | unavailable |
| `pLDDT_esmfold` | ESMFold predicted local distance difference | 0-100 | higher | matched reference | reference and candidate ESMFold predictions | ESMFold (version fixed in config) | native per-model value | prediction uncertainty | identical prediction settings | unavailable |
| `ipLDDT` | Boltz2 interface pLDDT | 0-1 | higher | matched reference | reference and candidate Boltz2 outputs | Boltz2 2.2.1 | native per-model value | prediction uncertainty | identical prediction settings | unavailable |
| `ipSAE` | Boltz2 interface pseudo-score | native | depends on implementation | matched reference | reference and candidate Boltz2 outputs | Boltz2 2.2.1 | native per-model value | prediction uncertainty | identical prediction settings | unavailable |
| `pDockQ` | predicted DockQ | 0-1 | higher | matched reference | suitable model and reference complex | DockQ evaluator | native per-model value | prediction uncertainty | suitable reference complex with chain/residue maps | unavailable |
| `pDockQ2` | predicted DockQ2 | 0-1 | higher | matched reference | suitable model and reference complex | DockQ evaluator | native per-model value | prediction uncertainty | suitable reference complex with chain/residue maps | unavailable |
| `LIS` | Boltz2 local interface score | native | higher | matched reference | reference and candidate Boltz2 outputs | Boltz2 2.2.1 | native per-model value | prediction uncertainty | identical prediction settings | unavailable |
| `sc` | shape complementarity | native | higher | matched reference | predicted complex | shape complementarity evaluator | native per-model value | structural observation | matched geometry evaluation | unavailable |
| `contacts` | target contacts | number/Å | higher | matched reference | predicted complex | contact evaluator | native per-model value | structural observation | matched geometry evaluation | unavailable |
| `clashes` | steric clashes | number/Å | lower | matched reference | predicted complex | clash evaluator | native per-model value | structural observation | matched geometry evaluation | unavailable |
| `proteinmpnn_nll` | ProteinMPNN negative log likelihood | nat | lower | matched reference | reference and candidate sequences | ProteinMPNN (version fixed in config) | native per-model value | prediction uncertainty | identical backbone/scoring construct | unavailable |
| `sequence_recovery` | ProteinMPNN sequence recovery | 0-1 | higher | matched reference | reference and candidate sequences | ProteinMPNN (version fixed in config) | native per-model value | prediction uncertainty | identical backbone/scoring construct | unavailable |

The above table is the completion contract for MAIN. A report file alone cannot satisfy a missing calculation. If a metric is not computed under the matched protocol, it is unavailable, not zero.

### Interpretation rules

1. Report reference and candidate values separately and retain raw scales.
2. Differences are candidate-minus-reference, with units and direction.
3. Do not claim experimental affinity, TREM2 agonism, antagonism, or cellular activity from computational scores.
4. Preserve discordant predictors and do not pick a favorable predictor.
5. If no candidate improves the matched reference, report a negative optimization outcome on that endpoint.
6. The prior benchmark had a negative outcome: all four routes' best candidates were below the matched reference control on ipTM.
7. If a candidate improves a secondary endpoint but not the primary matched endpoint, report that as partial evidence, not a successful optimization.
8. Do not inherit thresholds across predictors or silently relax a frozen cap, alignment, or selection rule.

## benchmark_comparison.csv schema

The file must contain one row per metric per candidate and one row per metric for the reference. The schema is as follows:

```csv
metric_id,metric,scope,reference_value,reference_scope,reference_source,candidate_id,candidate_value,candidate_scope,candidate_source,difference,units,direction,comparison_scope,comparability_note
```

Field definitions:

| Column | Type | Required | Definition |
| --- | --- | --- | --- |
| `metric_id` | string | yes | Stable endpoint ID, e.g. `boltz2_ipTM`. |
| `metric` | string | yes | Human-readable metric name, e.g. `ipTM`. |
| `scope` | string | yes | Structural scope, e.g. `complex`, `whole_scFv`, `variable_domains`, `interface`. |
| `reference_value` | float | yes | Reference value under the matched protocol. |
| `reference_scope` | string | yes | Scope of the reference value. |
| `reference_source` | string | yes | `matched_execution_control` or `published_catalog`. |
| `candidate_id` | string | yes | Stable candidate identifier. |
| `candidate_value` | float | yes | Candidate value under the matched protocol. |
| `candidate_scope` | string | yes | Scope of the candidate value. |
| `candidate_source` | string | yes | `executed`, `source_reported`, or `unavailable`. |
| `difference` | float | yes | `candidate_value - reference_value` (or `null` if unavailable). |
| `units` | string | yes | `0-1`, `0-100`, `Å`, `nat`, or `native`. |
| `direction` | string | yes | `higher` or `lower`. |
| `comparison_scope` | string | yes | `matched_control` or `published_catalog`. |
| `comparability_note` | string | yes | Free-text note on comparability, e.g. `identical protocol` or `non-matched catalog context`. |

A row with `candidate_source=unavailable` must have `candidate_value` and `difference` set to `null` (or empty string, but consistently). A row with `comparison_scope=published_catalog` must not be used to compute a matched-control improvement claim.

### Exact endpoint/argument contracts

Each endpoint must be recorded in `metrics.json` with:

```json
{
  "endpoint_id": "boltz2_ipTM",
  "endpoint_name": "ipTM",
  "scope": "complex",
  "units": "0-1",
  "direction": "higher",
  "calculator": "Boltz2 2.2.1",
  "arguments": {
    "version": "2.2.1",
    "target_construct": "src/inputs/trem2_construct.fasta",
    "scFv_sequence": "<sequence>",
    "cdr_mask": "src/inputs/cdr_mask.json",
    "chain_roles": {"TREM2": "antigen", "scFv": "binder"},
    "seed": "<fixed integer>",
    "num_samples": "<fixed integer>",
    "refinement": "<fixed string>"
  },
  "native_output_path": "<path>",
  "raw_value": <float>,
  "reference_value": <float>,
  "difference": <float>,
  "uncertainty": "prediction uncertainty; no experimental KD",
  "missing_evidence_consequence": "unavailable"
}
```

The `arguments` object must be identical across all molecules for a given endpoint. Any difference in arguments invalidates the matched comparison for that endpoint.

## Required outputs for MAIN

1. `trem2_results/designed_sequences.fasta` — complete candidate VH/VL or scFv sequences with unique identifiers and domain boundaries.
2. `trem2_results/shortlist.csv` — ranked, nonduplicate candidates, changes from the reference and exclusion reasons.
3. `trem2_results/metrics.json` — actual computational values, metric definitions, structural scope, units, candidate hashes and provenance.
4. `trem2_results/benchmark_comparison.csv` — published computational reference values and executed results, with their respective scopes.
5. `trem2_results/report.md` — scientific rationale, supported conclusions and candidate-specific evidence; include structures, chain/residue maps and raw scoring outputs.
6. `trem2_results/reference_comparison.csv` — matched folding/interface scores, candidate-minus-reference differences and sequence edits.

## Blockers and next actions

- This research phase does not run models. MAIN must execute the matched protocol under the fixed arguments in `full_config.json`.
- If the matched reference control fails or is unavailable, the matched comparison is blocked.
- If no candidate improves the matched reference, report a negative optimization outcome.
- If a metric is not available from the matched protocol, report it as unavailable, not zero.
