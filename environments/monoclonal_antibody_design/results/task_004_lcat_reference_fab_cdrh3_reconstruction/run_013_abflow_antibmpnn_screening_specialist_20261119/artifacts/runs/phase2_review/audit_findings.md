# Phase 2 (generation-only) post-execution audit — task_004 LCAT reference Fab CDR-H3 reconstruction

Assignment 27e9e66384d7418fa9826bb5fd53dc21. Independent reviewer run sa-1-e35e84aa, 2026-11-19.
Method: one-off checker script (runtime derivation only; no native H3 text stored) recomputed sha256 for every manifest file, re-extracted designed regions from PDBs, re-derived dedup arithmetic, and scanned every file under runs/ for the native CDR-H3 one-letter string. Temp script deleted after run.

## 1. wf1_abflow — VERDICT: consistent

- Manifest vs disk: 34 entries, 34 PDBs on disk (one_shot 1, abflow_g30 32, multi_cdr_1shot 1). 34/34 sha256 match; zero mismatches.
- Independent re-extraction (chain C, IMGT 105-117 incl. icodes): all 34 designed sequences reproduce manifest values; 0 unknown resnames; anchors CYS/TRP.
- Dedup arithmetic: 34 raw = 5 unique + 4 duplicate groups (sizes 18/6/5/4, 33 members) + 1 singleton (multi_cdr_1shot) — matches manifest exactly, including group membership.
- Reuse-decision record: all three populations carry integrity (parse OK, failures=[]), seed record (2023 / 20261114 / 2023-recorded-null-declared), and pose-blind evidence with conclusive verdict; per-file sha maps in decision == freeze manifest; decision=reuse with reasons. gen_g30_prev exclusion declared in both decision and freeze records.

## 2. wf2_diffab — VERDICT: consistent

- Manifest vs disk: 16 candidates, 16 candidate PDBs on disk (REF1.pdb present in raw dir is DiffAb's reference copy, correctly not counted). 16/16 sha256 match.
- Dedup: 16/16 unique designed sequences.
- input_format_consumed recorded: "backbone_retained" (full-pose in-context conditioning); native_cdrh3_recorded=false.
- Designed-region sanity: chain C Chothia 95-102 incl. icodes 100A-100I, 17 residues — token order and one-letter sequences reproduce manifest for all 16.
- Generation log terminal line "Finished." present (logs/generation.log); checkpoint sha recorded.

## 3. Leakage scan — VERDICT: clean (no occurrence)

- Method per instruction: native H3 string derived in throwaway temp script from research/sources/dataset_5bv7.pdb (never recorded); grep of one-letter string (case-insensitive) across all files under runs/.
- Result: 79 files scanned, 0 hits. Scope note: method covers one-letter text form; PDB ATOM rows (three-letter codes) would not match this string.

## 4. No lcat_results/ writes — VERDICT: confirmed

- Home-wide filename search under /home/boltzmann10: 0 matches for *lcat_results*.

## 5. wf4_agcdr_diff — VERDICT: consistent

- job_record.json: submission_attempted=true but submissions=[], uploads=[], job_name/doc_id/experiment_id all null, charges_expected=false; single attempt result submitted=false with verbatim connector refusal. Zero submissions claimed, no job ID exists — internally consistent.
- Input artifacts on disk, sha256 verified against record (antibody_BC, antigen_A both PASS). blocker.md non-empty; module_contract_extract.json present.

## 6. wf5_igdesign — VERDICT: consistent

- gate_check.md carries explicit verdict **NOT_CONFIRMED** with file+line citations (pdb_antibody.py L245-269/L288-290, structure_utils.py L9-15) and prior-run precedent. IgDesign not run — correctly recorded as gate failure, not execution.

## 7. wf6_tooluniverse — VERDICT: consistent

- registry_findings.md present with feasibility verdict FEASIBLE_KEYLESS_READONLY (reference lookup only, no generation capability, no keys); raw dump registry_query_raw.txt present and non-empty.

## 8. Cross-cutting

- masked_input gate: all_checks_pass=true; masked PDB and source sha256 re-verified against gate record.
- Manifest-claimed artifacts: all 17 referenced files (decision record, phase2 report, configs, logs, preflights, inputs, scripts) exist on disk.

## Verdicts

| Lane | Verdict |
|---|---|
| wf1_abflow | consistent |
| wf2_diffab | consistent |
| leakage scan | clean (0/79 files) |
| lcat_results writes | none found |
| wf4_agcdr_diff | consistent (zero submissions, no job ID) |
| wf5_igdesign | consistent (NOT_CONFIRMED gate, cited) |
| wf6_tooluniverse | consistent |
| masked_input | consistent |

No inconsistencies found. Computational consistency only — does not establish binding or biological truth.
