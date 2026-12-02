# Matched benchmark protocol — EGFR reference-guided scFv optimization

Task ID: `task_008_egfr_scfv_design`
Phase: `resume_research`
Status: research protocol only; no models, jobs, uploads, or scientific calculations were started in this assignment.

## Comparator and control panel

- Primary matched comparator/control: cetuximab scFv `vast-bear-marble`, prepared from the experimental 1YY9 cetuximab–EGFR Fv.
- Exact matched construct: VH 1–119, 15-residue `(G4S)3` linker, VL 1–107; 241 residues total. Preserve chain roles and source-to-prepared residue maps.
- Editable regions, Chothia: VH CDR1 26–32, CDR2 52–56, CDR3 98–108; VL CDR1 24–34, CDR2 50–56, CDR3 89–97. All framework residues and the linker are protected.
- Controls are not merely sequence labels. The reference must be prepared and evaluated with the same target construct, masks, model versions, prediction settings, scoring definitions and aggregation code as every candidate.
- Preserve required VH/VL disulfides, VH-before-linker-before-VL domain order, pairing, and no changes outside the declared CDR positions. Any out-of-scope edit invalidates that candidate for the matched comparison.
- If an additional independent EGFR scFv is used, it is a secondary control only. It cannot substitute for the matched cetuximab comparator or be treated as a threshold for this task.

## Identical target and scoring preparation

1. Use the exact saved 613-residue prepared EGFR construct for every complex calculation. Do not substitute a new EGFR PDB sequence, trim it, add/remove glycosylation context, or change its chain/residue map.
2. Freeze the target preparation and antibody preparation files before execution. Store both inputs, maps/masks, preparation hashes and versions in the run package. A changed input invalidates all downstream comparisons.
3. Use the same target construct and prediction parameters for reference versus candidate complex predictions. Preserve relevant extracellular-domain, glycosylation and assembly context where the selected evaluator requires it.
4. Use the same single-chain preparation and parameter settings for whole-scFv folding evaluation.
5. For sequence–structure compatibility, score each submitted sequence on its own predicted scFv backbone under identical ProteinMPNN settings. Do not mix original-sequence-on-original-backbone, catalog redesigned-sequence, or candidate-on-reference-backbone scores in one comparison.
6. Freeze model/tool versions and every seed/sampling setting before ranking. If multiple models are run, record their versions separately; do not average scores with different scales or definitions into an unlabeled composite.
7. Preserve raw native outputs, not only extracted numbers. Re-extracted or normalized values must link back to raw metric arrays/files.

## Endpoint definitions, scopes and units

| ID | Scientific meaning and definition | Unit/scale/direction | Structural scope | Comparator/control and matched inputs | Required data and calculation | Match conditions and uncertainty/missing evidence |
| --- | --- | --- | --- | --- | --- | --- |
| `E01_reference_integrity` | VH/VL identity, domain order, required disulfides, linker length/sequence, and allowed CDR edits | Boolean/count; higher integrity preferred | Sequence/construct; paired VH/VL plus linker | Exact cetuximab `vast-bear-marble` prepared sequence, 1YY9-derived mapping, declared CDR ranges | Alignment/identity and edit-position audit against the frozen reference; report changed positions and any out-of-scope change | Reject any candidate with framework, linker, pair, disulfide or order deviation. Missing map/mask means endpoint unavailable, not zero. |
| `E02_proteinmpnn_own_backbone` | ProteinMPNN negative log likelihood for each sequence on its own predicted scFv backbone | Score in source ProteinMPNN scale; lower is preferred | Whole scFv sequence paired with its independently predicted backbone | Same reference and candidates, same ESMFold/backbone preparation, same scoring parameters | Run ProteinMPNN only after the matched backbone prediction; retain raw log-likelihood outputs | This is a computational compatibility score, not affinity. If backbone predictions differ in version/settings, the comparison is invalid. No recovery value unless a separate redesign endpoint is explicitly computed. |
| `E03_esmfold_pLDDT_whole` | Mean ESMFold per-residue pLDDT over the complete 241-residue scFv | 0–100; higher preferred | Whole structure, all VH, linker and VL residues | Reference and candidates with identical single-chain sequence format and prediction settings | Mean of native pLDDT array; retain per-residue array and denominator | Missing residues or a different chain composition makes the value incomparable. Confidence does not establish function or affinity. |
| `E04_esmfold_pLDDT_VH` | Mean ESMFold pLDDT over the exact prepared VH residues (1–119) | 0–100; higher preferred | VH domain only | Same prediction and residue map as `E03` | Mean over VH mask; retain mask hash | Domain scores may conflict with whole-structure score; never replace whole-structure endpoint. |
| `E05_esmfold_pLDDT_VL` | Mean ESMFold pLDDT over the exact prepared VL residues (1–107) | 0–100; higher preferred | VL domain only | Same prediction and residue map as `E03` | Mean over VL mask; retain mask hash | As above; no inferred antibody affinity. |
| `E06_esmfold_pLDDT_linker` | Mean ESMFold pLDDT over the exact 15-residue linker | 0–100; higher preferred | Linker only | Same prediction and residue map as `E03` | Mean over linker mask; retain mask hash | If the selected evaluator cannot assign reliable per-residue confidence to this region, report unavailable rather than extrapolating from nearby domains. |
| `E07_complex_ipTM` | Boltz2 interface-predicted TM for the antibody–EGFR complex | 0–1; higher preferred | Whole predicted antibody–EGFR interface/assembly | Same 613-residue EGFR construct, chain map, prediction version and settings for reference and candidates | Extract native ipTM and retain model/archive | This is predicted complex confidence, not measured binding. A lower ipTM does not prove loss of binding, and a higher value does not prove improvement. |
| `E08_complex_pTM` | Boltz2 per-residue/predicted TM for the complex (use the tool’s exact output definition) | 0–1; higher preferred | Whole predicted antibody–EGFR complex; report the native aggregation scope explicitly | Same complex preparation and Boltz2 settings as `E07` | Extract native pTM as reported; do not reinterpret it as a different TM | If Boltz2’s native output uses a different definition or aggregation, preserve that definition and do not force an aggregate not present in the raw result. |
| `E09_epitope_contacts` | Number and identity of contacts between the declared cetuximab binding region/CDRs and the prepared EGFR construct | Count of residue-residue contacts; report contact list and distance cutoff | Interface between declared antibody binding region and EGFR | Same 1YY9-derived Fv/contact mask, EGFR residues, and predicted complex used for comparator | Define contact cutoff before execution, map antibody CDR and EGFR residues, calculate contacts from native model; retain distance matrix/contact file | Use one cutoff for all sequences. Different epitope masks or predicted poses block direct comparison. Contacts are structural, not functional assay evidence. |
| `E10_interface_geometry` | Interface geometry for the predicted antibody–EGFR complex, including accessible/buried area if natively available, plus domain orientation/linker geometry | Å², Å, degrees, or other native units as applicable; define before execution | Interface plus whole-assembly context | Same target, antibody construct and Boltz2/model settings | Calculate from native predicted complex after validation of chains and residue maps; retain raw measurements | Do not report DockQ or docking accuracy without suitable native/reference complex coordinates and valid chain/residue maps. Prediction-versus-prediction agreement is model agreement, not docking accuracy. |
| `E11_full_target_clashes` | Steric overlap/clash count and magnitude across the full antibody–EGFR assembly | Native clash tool’s count/energy unit (recorded exactly) | Full predicted assembly including EGFR and all antibody chains | Same atom preparation, cutoff and evaluator for reference and candidates | Use the selected evaluator’s native clash metric; retain threshold and output | If the evaluator lacks a validated clash metric for this construct, mark unavailable and request one; do not invent a cutoff-based score or call it official. |
| `E12_developability` | Applicable computational developability/liability profile (e.g. predicted instability, aggregation, hydrophobicity, PTMs) | Only native tool units/scales | Whole scFv unless a tool-specific regional definition is explicit | Same sequence construct and tool version; comparator is the reference scFv | Run an explicitly selected developability evaluator only if available and appropriate | These are computational liability estimates, not immunogenicity, stability, or experimental developability. If no validated tool is granted, endpoint is unavailable, not zero. |
| `E13_diversity_and_uncertainty` | Nonredundancy among qualified candidates and computational uncertainty (repeat/sample variance if available) | Pairwise identity %, Hamming distance, or native diversity metric; uncertainty in native units/standard deviation | Candidate set, with per-candidate sequence and structural evidence | All qualified candidates plus reference | Calculate after eligibility filtering; report repeats/seeds or sampling uncertainty only if actually run | Without repeated predictions, state single-sample uncertainty; do not imply robustness. Preserve discordant predictions rather than selecting a favorable model. |

### Conditional and out-of-scope endpoints

- `E14_recovery`: sequence recovery is required only if MAIN actually runs a redesign/reconstruction calculation. It is not required for scoring submitted sequences on their own backbones and is distinct from catalog redesign recovery.
- DockQ/docking accuracy: not available unless the selected workflow supplies a suitable native/reference complex and valid chain/residue maps. It is not implied by Boltz2 or ESMFold outputs.
- Experimental affinity, function, EGFR inhibition, immunogenicity, or measured KD: not produced by this computational protocol. Published values and measured experimental records remain separate from these predictions.
- A 0–100 composite score is not required. Do not combine metrics with incompatible scales into a pseudo-score.

## Ranking criteria

1. First filter for `E01_reference_integrity`; out-of-scope candidates are excluded and retained in an exclusion table with the exact violation.
2. Among eligible nonduplicate candidates, report endpoint differences from the matched reference explicitly. Do not rank only by one confidence metric.
3. Primary matched comparison is candidate versus reference, not candidate versus a catalog aggregate. Report each endpoint separately and flag missing endpoints.
4. A candidate must have a complete, valid set of applicable structural inputs to be ranked on that endpoint. Missing evidence is not a zero and does not become favorable.
5. Preserve and report discordant predictors/models. If a positive/reference control fails a required matched calculation, block that endpoint comparison rather than select a favorable alternative.
6. Shortlist candidates with the strongest supported matched evidence, not necessarily the largest single-metric gain. Explicitly state no endpoint establishes experimental affinity or EGFR inhibition.
7. If a candidate improves sequence–structure compatibility or single-chain confidence but worsens complex ipTM/interface geometry, report the conflict rather than choosing a favorable endpoint.

## Separation of published and calculated values

- Published/reference values are the ProteinBase 21-record EGFR scFv catalog snapshot and its reported ranges in `reference.md`. These are source-reported external context.
- Published ProteinMPNN original-sequence score range 1.4344–1.4958 is not a direct threshold for this task because its source sequence/backbone prediction settings were not reproduced exactly.
- Catalog redesigned-sequence scores and recovery describe the catalog’s own redesign calculation and must never be mixed with candidate-on-own-backbone scores.
- Matched cetuximab `vast-bear-marble` comparator values must be recalculated under this task’s exact preparation/settings; do not copy catalog values as matched experimental or computational results.
- Calculated values are those produced by this task’s runs and native outputs. Keep `source-reported`, `calculated`, `measured-experimental`, `unavailable`, and `not-applicable` values in separate columns and evidence classes.
- If a value is a panel aggregate, label it as an aggregate and never assign it to a newly designed molecule.

## What MAIN must execute and deliver

The following are execution requirements for MAIN only; this specialist did not run or request scientific execution.

1. Reuse or repair the exact frozen 613-residue EGFR construct and cetuximab `vast-bear-marble` scFv preparation from the authorized task source. Verify 241 residues, VH/VL lengths, linker, pairing, disulfides, and the 1YY9-derived map before generation.
2. Generate/evaluate only candidates within the declared six CDR ranges; record every change and parent attribution.
3. Run the matched complex evaluator (same target and settings) on the reference and every eligible candidate, retaining raw Boltz2/native outputs for ipTM, pTM, geometry, contacts and full-target clashes.
4. Run matched single-chain ESMFold prediction on reference and candidates; calculate whole, VH, VL and linker pLDDT means from native arrays.
5. Run matched ProteinMPNN own-backbone scoring on every eligible sequence, with the reference recomputed under the same definition; retain raw likelihood outputs.
6. If a developability evaluator is selected and available, run it under identical sequence construction and version; otherwise explicitly mark `E12` unavailable.
7. Compute diversity and uncertainty only from actual candidate data and actual repeated/sample outputs; otherwise report uncertainty as single-sample and do not claim reproducibility.
8. Produce a ranked `shortlist.csv` with endpoint columns, matched reference differences, units/scopes, model versions, sequence hashes, and exclusion reasons.
9. Produce `metrics.json` and `benchmark_comparison.csv` separating published catalog values from calculated matched values, with per-row source/evidence type and calculation scope.
10. Save raw prediction archives, per-residue arrays, maps/masks, configuration hashes, native tool outputs and candidate structures under the run’s `raw/`, `structures/`, inputs and results directories.
11. Produce `reference_comparison.csv` containing matched reference/candidate values, differences, exact sequence edits, and structural scope; do not include catalog aggregates as if they were matched calculations.
12. If a required reference control cannot be evaluated under matched conditions, stop that comparison and report the missing control rather than replacing it with a different construct.

## Evidence and provenance

- Task definition: `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_008_egfr_scfv_design.md` (SHA-256 `7fda3b20f869bb6caf8f66d61cc89a17904c1407ab72d24a45a9802d9ff8524a`).
- Published benchmark: `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/reference.md`.
- Existing calculated benchmark context: `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md` (run IDs `run_001_antibmpnn_matched` and `run_002_esmfold_proteinmpnn_evaluation`).
- Environment contract: `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/ENVIRONMENT_SPEC.md`.

## Findings, uncertainty, blockers and next action

- This protocol defines endpoints and match conditions before execution; it is not a scientific result and contains no calculated candidate performance.
- Published ranges do not establish matched improvement and must remain distinct from calculated values. The matched comparator must be recomputed under the exact task preparation.
- No current task-root `designed_sequences.fasta`, `shortlist.csv`, `metrics.json`, `benchmark_comparison.csv`, `reference_comparison.csv` or `report.md` was observed in the authorized output directory; these remain missing deliverables for the remaining execution phase.
- If any model version, target construct, mask, or scoring parameter changes after the protocol is frozen, affected comparisons must be labeled unmatched and revalidated rather than reused.
- Next action for MAIN: execute the above matched endpoint table and produce the listed outputs only after confirming the frozen inputs and positive reference control.
