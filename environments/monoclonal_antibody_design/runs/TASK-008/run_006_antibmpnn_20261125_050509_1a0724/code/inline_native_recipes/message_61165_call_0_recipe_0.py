from pathlib import Path
import json, hashlib
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
def sh(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
# README for resume package, documenting layout and provenance (no new scientific claims)
readme = """# Task 008 EGFR scFv design — resume package

This directory completes `task_008_egfr_scfv_design` from saved state. Accepted
scientific runs `run_001_antibmpnn_matched` and `run_002_esmfold_proteinmpnn_evaluation`
were reused without resubmission; only missing work was executed in MAIN.

## Layout
- `egfr_results/` — the `antibody_design_bundle` deliverable:
  `designed_sequences.fasta`, `shortlist.csv`, `metrics.json`,
  `benchmark_comparison.csv`, `reference_comparison.csv`, `report.md`,
  plus additive `e12_developability.json` and `missing_endpoint_metrics.json`.
- `src/e12_developability.py` — MAIN driver for the E12 endpoint, using the
  identical code contract (Biopython `peptides.Peptide`, whole 241-aa scFv,
  canonical Cys set [22,95,157,222]) as the accepted run_001 screen.
  Executed with `/home/boltzmann10/anaconda3/envs/mlfold/bin/python`.
- `.execution/` — task-owned durable ledger: `ledger.sqlite3`, `plan.json`,
  evidence/receipt JSONs, imported research returns, and `history/` archives
  of pre-repair bytes and the pre-reconcile ledger.
- `research/` — verified research artifacts and the independent result review
  (`final_result_review.json` superseded by `final_result_review_v2.json`).
- `RESOURCE_PROTOCOL.md` — campaign shared resource/lock protocol.

## Corrections made after the first independent review
1. Reference sequence: the initial bundle used s02's sequence as the
   reference; corrected to the authoritative run_002 reference (verified
   identical to the Boltz2/ESMFold reference PDB chain A). s02 is distinct
   from the reference with 19 genuine CDR-only mutations.
2. Clash prose: report.md now states s14 has 1 full-target heavy-atom clash
   (<1.5 A); all other candidates and the reference have zero.
3. E12 developability: executed under a verified identical-contract path;
   no longer listed as unavailable.

## Result
Honest computational negative for predicted interface confidence: no candidate
exceeds the matched reference Boltz2 ipTM (best s15 0.8549 vs 0.9065). s18 has
the lowest own-backbone ProteinMPNN NLL (1.4510 vs 1.4692). All six candidates
are eligible, CDR-only and sequence-distinct. No experimental affinity,
inhibition or stability is claimed. Independent review verdict:
`accept_with_notes`, no unresolved required items.
"""
(ROOT/'README.md').write_text(readme)
print('README.md written')
# Final inventory
print('\n=== task root ===')
for p in sorted(ROOT.iterdir()):
    if p.is_dir(): print(f'  [dir]  {p.name}')
    else: print(f'         {p.name} ({p.stat().st_size}B)')
print('\n=== egfr_results ===')
for p in sorted((ROOT/'egfr_results').iterdir()):
    if not p.name.startswith('.'):
        print(f'  {p.name}: {sh(p)[:16]}... ({p.stat().st_size}B)')
