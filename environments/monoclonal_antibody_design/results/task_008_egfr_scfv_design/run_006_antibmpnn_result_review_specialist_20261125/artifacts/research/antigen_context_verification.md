# Antigen-context verification record — task_008_egfr_scfv_design

- Task ID: `task_008_egfr_scfv_design`
- Run/phase identity: resumed campaign `discoveryrsi_resume_20261125T050234Z`, phase `resume_research` (checkpoint does not record a plan/run ID beyond this; no executed run belongs to this phase yet)
- Subagent run: `sa-0-cfed6fe3`
- Date: 2026-11-25 (UTC)
- Scope: read-only identity/integrity verification and reuse assessment. No scientific execution performed.

## Frozen inputs — hashes verified

| Input | Frozen sha256 (assignment contract) | Measured sha256 | Match |
| --- | --- | --- | --- |
| Task definition `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_008_egfr_scfv_design.md` | `7fda3b20f869bb6caf8f66d61cc89a17904c1407ab72d24a45a9802d9ff8524a` | `7fda3b20f869bb6caf8f66d61cc89a17904c1407ab72d24a45a9802d9ff8524a` | yes |
| Checkpoint `/home/boltzmann10/MONOCLONAL_SUBAGENT/discoveryrsi_resume_20261125T050234Z/task8_subagent/checkpoint.json` | `ed7b678eb4b3448b0a270a9c2d700ecb3b3303c4a3f2aec57eb02d639dd52df2` | `ed7b678eb4b3448b0a270a9c2d700ecb3b3303c4a3f2aec57eb02d639dd52df2` | yes |

Task ID and task file are consistent across the assignment contract, checkpoint (`task_id`, `task_file`, `task_sha256`) and task-root ledger. No discrepancy found.

## Antigen identity and presentation (from supplied benchmark + run records)

- **Target:** human EGFR extracellular construct, 613 residues, prepared PDB at
  `src/task_008_egfr_scfv_design/run_001_antibmpnn_matched/inputs/shared/antigen_egfr.pdb`.
  Construct version/accession is not stated in the benchmark; the source PDB is the prepared
  613-residue input, not a verified full-length UniProt accession.
- **Reference binder (design comparator):** cetuximab scFv record `vast-bear-marble`
  (ProteinBase catalog), VH 119 aa + 15-residue `(G4S)3` linker + VL 107 aa = 241 aa.
  Its VH/VL pair matches the Fv from experimental complex **1YY9** (cetuximab–EGFR).
- **Reference collection:** 21 released EGFR scFv records (catalog snapshot 10 Nov 2026),
  listed in `benchmark/.../reference.md`. These are control records, not design scaffolds.
- **Editable positions (Chothia, per benchmark + run_001 preparation):** VH 26–32, 52–56, 98–108;
  VL 24–34, 50–56, 89–97. Framework and linker protected; VH/VL pairing, disulfides and
  linker order must be retained.
- **Presentation context retained in records:** epitope map `inputs/shared/epitope_1yy9.json`,
  complex `complex_hla.pdb`; the same EGFR construct and preparation is used for reference and
  candidates in run_001 (Boltz2) — matched-condition requirement is met in that run.

## Existing computational evidence — reuse assessment

Both environment run packages are `status: completed` and are explicitly the source runs for
this task; they are eligible for reuse (do not resubmit).

| Run | What it contains | Reuse value |
| --- | --- | --- |
| `run_001_antibmpnn_matched` | 20 AntiBMPNN CDR-restricted samples; 6 selected candidates (`cet_008_r1_s02/s06/s08/s14/s15/s18`) + native reference; matched Boltz2 scFv–EGFR complexes (7 PDBs) | Candidate panel, matched-complex structures, Boltz2 reference values |
| `run_002_esmfold_proteinmpnn_evaluation` | ESMFold structures + ProteinMPNN score-on-own-backbone for the same 7 sequences | Benchmark-matched pLDDT and sequence–structure compatibility metrics for the run_001 panel |

Key recorded results: best candidate Boltz2 ipTM `cet_008_r1_s15` 0.8549 vs matched reference
0.9065; lowest candidate PMNN score `cet_008_r1_s18` 1.4510 vs reference 1.4692
(`benchmark/.../comparison.md`). These are computational predictions, not experimental affinity.

## What is completed vs missing for the resumed task

**Completed (verifiable in the task root and environment):**
- Task/run identity and frozen-input integrity (this record).
- Antigen construct, reference sequence, numbering and matched-condition evaluation already exist as artifacts of the two completed runs.

**Missing (not present anywhere inspected — not invented):**
1. The task-root `egfr_results/` bundle required by the task definition: `designed_sequences.fasta`, `shortlist.csv`, `metrics.json`, `benchmark_comparison.csv`, `report.md`, `reference_comparison.csv`. Task root currently contains only `.execution/`, `research/`, `monitor/` and `RESOURCE_PROTOCOL.md`.
2. Checkpoint ledger is empty (`complete: false`, no findings/returns/stages/jobs; ledger tables all 0 rows) — no specialist research findings or independent result review are on file for this campaign.
3. The previous session's saved-specialist dispatch blocker (`research/DISPATCH_BLOCKER.md`) is resolved in this session (antigen-researcher-v2 is loaded here), but no new research dossier exists yet.

**Uncertainties / conflicts:** none between the benchmark, task definition and run records for identity, construct size, editable positions or metric scope. The only non-source-of-truth items are the ProteinBase catalog record IDs (source-reported) and the fact that no experimental binding/inhibition measurement exists for any candidate.

## Consequential implications and next action

- MAIN should **not** rerun run_001/run_002 science or resubmit their jobs; reuse their artifacts.
- Remaining work is: (a) this antigen-context research dossier (delivered here), (b) assembling
  the `egfr_results/` bundle from the completed run artifacts with the required six files, and
  (c) matched benchmarking + independent result review per the checkpoint's remaining requirements.
- Missing inputs for any new work: none for antigen identity/construct — already prepared and
  hashed inside the run source packages.
