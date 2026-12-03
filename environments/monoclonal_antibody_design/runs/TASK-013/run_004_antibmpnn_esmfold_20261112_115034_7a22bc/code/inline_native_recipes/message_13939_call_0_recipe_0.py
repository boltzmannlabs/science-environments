import json

outdir = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign'
srcdir = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_013_c5_igdesign_cdr_redesign'

# validation.json
val = {
  "validation_scope": "packaging + run evidence",
  "timestamp": "2026-11-13T08:05:00Z",
  "task_id": "task_013_c5_igdesign_cdr_redesign",
  "run_id": "run_013_c5_igdesign",
  "checks": [
    {"check": "source_csv_sha256", "status": "pass", "value": "787d440681730f7b50cd4885324bc2ea3e0b14bddafbf67b4354d8e535b065ad"},
    {"check": "native_cdr_match_5I5K", "status": "pass", "value": "HCDR1/2/3 match PDB 5I5K VH chain exactly"},
    {"check": "design_run_hcdr3only", "status": "pass", "value": "AntiBMPNN doc 6af6b1203faf01920dce5b21, 100 sequences, positions 97-111"},
    {"check": "design_run_hcdr123", "status": "pass", "value": "AntiBMPNN doc 6af6b13e3faf01920dce5b2c, 100 sequences, positions 26-33,51-58,97-111"},
    {"check": "vl_preserved", "status": "pass", "value": "200/200 candidates"},
    {"check": "vh_length_preserved", "status": "pass", "value": "200/200 candidates"},
    {"check": "edits_confined_to_mask", "status": "pass", "value": "200/200 candidates"},
    {"check": "scrmsd_reference_selfcheck", "status": "pass", "value": "0.000 A (identical preparation reference vs itself)"},
    {"check": "structures_on_disk", "status": "pass", "value": "7 Boltz2 Fv PDBs in evidence/structures"},
    {"check": "designed_sequences_fasta_records", "status": "pass", "value": "402 (2 reference + 200 designed VH + shared VL in candidates.csv)"},
    {"check": "best_of_100_benchmark_aar", "status": "not_reproducible", "value": "released CSV has 62/67 samples"},
    {"check": "experimental_KD", "status": "out_of_scope", "value": "requires wet-lab SPR/BLI"}
  ],
  "packaging_pass": True,
  "scientific_coverage": "design_and_evaluation_complete; binding_validation_out_of_scope",
  "discarded": "one Boltz2 job (6af6be599a6c9ab9e9fe49d0) submitted with corrupted placeholder sequence; result unused"
}
json.dump(val, open(f'{outdir}/evidence/validation.json','w'), indent=1)

# README
readme = """# Results: task_013_c5_igdesign_cdr_redesign

## Run
run_013_c5_igdesign (completed 2026-11-13): full end-to-end execution.

## What was done
- Benchmark audit: AAR from released CSV; scRMSD reference transcribed (ABB2/ABB3/ABB3-LM/ESMFold).
- New design: AntiBMPNN (Boltzmann), 2 scopes x 100 sequences, constraints verified 200/200.
- Evaluation: AAR (native recovery) + scRMSD (Boltz2 Fv predictions, framework-superposed, reference self-check 0.000 A).
- Shortlist: 6 top candidates + native reference control.

## Key numbers
- New-run AAR HCDR3: 1-shot 0.3480 / best-of-100 0.6000 (HCDR3-only); benchmark released: 0.4828 / 0.5333 (best-of-62).
- Best candidate scRMSD: h3only_s063 H3 1.590 A, Fv 0.479 A.

## Completion status
- Design + evaluation: COMPLETE
- Benchmark AAR comparison: COMPLETE (best-of-100 labelled best-of-62/67)
- Binding (KD/binder): out of scope (wet-lab)

## Files
report.md (full report), benchmark_report.md, benchmark_comparison.csv, metrics.json,
shortlist.csv, candidates.csv (200), designed_sequences.fasta (402 records),
evidence/raw/ (design artifacts, evaluation data, job registry), evidence/structures/ (7 PDBs), evidence/validation.json
"""
open(f'{outdir}/README.md','w').write(readme)
print("wrote validation.json + README.md")