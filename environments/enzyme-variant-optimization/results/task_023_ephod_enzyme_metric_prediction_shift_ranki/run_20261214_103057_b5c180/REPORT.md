# REPORT — task_023_ephod_enzyme_metric_prediction_shift_ranki

Approach: agent-alone.
Parent: Trichoderma reesei Cel7A (UniProt P62694), GH7 cellobiohydrolase, 513 aa.
Primary metric: predicted pH_opt (EpHod, Boltzmann ENZ_PROP, property_name=['pHPred'], ph_predictor='ensemble', seed=0).

## Workflow
1. Parent identity: fetched the public UniProt P62694 record via ToolUniverse (no PDB/fragments — sequence-only task).
2. Constrained mutation search: 111 charged/polar core positions (D/E/H/K/R/N/Q, positions 18-453, excluding 26 protected catalytic/disulfide-adjacent positions and the signal peptide/CBM/linker). Local ESM2-8M (esm2_t6_8M_UR50D) log-likelihood screen of single substitutions (666 singles).
3. Round 1: 8 top singles + 2 combined (top-4 and top-8) → Boltzmann ENZ_PROP job 6b1fcb69edf2d513078f1d71.
4. Round 2 (results-driven revision): extending round1_combined_top4 with the 3 best fresh single edits (and a 2-extension combined). Local ESM2 re-screen (666 singles), then ENZ_PROP job 6b1fcc76edf2d513078f1e24.
5. Parent measured by ENZ_PROP job 6b1fc8c4edf2d513078f1c41 (5 min).
6. Selection sealed in selection.csv + selection_seal.json, parent excluded, ranks contiguous from 1.

## Headline numbers (predicted pH_opt, no experimental validation)
- Parent: pH_opt = 3.8915 (rlat 3.7974, svr 3.9857)
- Top candidate: round1_combined_top4 (H28N;N236R;N341R;E425R) pH_opt = 3.9952 (delta +0.104)
- Round-2 candidates: top 3 are pH_opt 3.9920, 3.9827, 3.9804 (delta +0.1005, +0.0912, +0.0889)
- All 5 sealed candidates beat the parent by >= +0.089 pH units (predicted).

Secondary gate (pre-registered plausibility): ESM2 delta log-likelihood vs parent >= -1.0. All sealed candidates pass by wide margins (+5.4 to +6.9).

## Selection (final, parent excluded)
1. round1_combined_top4 — pH_opt 3.9952 (+0.1037) — 4 edits — sha 4cac4a2f8c74...
2. round2_ext_01_p59HN — pH_opt 3.9920 (+0.1005) — 5 edits — sha d1c1fb223087...
3. round1_combined_top8 — pH_opt 3.9857 (+0.0942) — 8 edits — sha 9ae7a9a8d7fc...
4. round2_ext_02_p245HN — pH_opt 3.9827 (+0.0912) — 5 edits — sha 8087df0df15d...
5. round2_ext_03_p245HD — pH_opt 3.9804 (+0.0889) — 5 edits — sha 1906b7add471...

## Caveats / open items
- All predictions are EpHod-ensemble (boltzmann) estimates from a single seed; no experimental validation.
- ESM2-8M is a small proxy; delta_esm2_ll is a sequence-plausibility gate, not a function score.
- No structure prediction or catalytic-geometry check was run — the task brief is sequence-only and pH_opt is the target endpoint; sequences longer than 512 aa are within a single EpHod pass; observed outputs were verified to match input sequences exactly.
- ph_opt for the parent is 3.8915, an unusually low value for a cellulase (expected ~5-7) — this is the model's ensemble output, not an experimental value; treat all numbers as model-predicted, not measured.
- No candidates were excluded for catalytic-feature preservation beyond static constraints (catalytic nucleophile/acid-base and disulfides protected; no edits to those positions); the actual geometry was not checked.

## Job IDs and provenance
See jobs.json and provenance.json.
