import pathlib, json, hashlib, csv
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
p=RES/'report.md'; s=p.read_text()
s=s.replace('Frozen inputs and hashes are recorded in `run.json` and `src/.../inputs/`. Task and benchmark reference SHA-256 values were verified against `input_pins.json` with no drift.',
 'Frozen inputs and hashes are recorded in `run.json` and `src/.../inputs/`. The pinned task definition and the science-environments benchmark reference SHA-256 values match `input_pins.json`. A separate benchmark-folder copy of `reference.md` has a different hash and wording but identical Table 2 numbers; the pinned copy is authoritative, and this difference is recorded rather than called "no drift".')
s=s.replace('Five fixed seeds, 10 steps, temperature 1, chunk size 32, one sample per seed',
 'Five fixed seeds, 10 steps, temperature 1, one sample per seed; chunk size 32 except one documented WF-A retry')
s=s.replace('Five fixed seeds, 10 steps, temperature 1, chunk size 32, one sample per seed)',
 'Five fixed seeds, 10 steps, temperature 1, one sample per seed; chunk size 32 except one documented WF-A retry)')
s=s.replace('a transient OOM and a checkpoint-download attempt were diagnosed and repaired by reusing verified checkpoint bytes, without changing scientific settings.',
 'a transient OOM on WF-A seed 20261129 was repaired by re-running that seed with chunk_size 16 (documented resource-only deviation; sampling settings, model, inputs, seed and outputs are otherwise unchanged), and a checkpoint-download attempt was repaired by reusing verified checkpoint bytes.')
s=s.replace('Native identity (AAR 1.0, RMSD 0 Å), scrambled-CDR negative and matched-input controls are specified in `raw/scoring/controls.json`.',
 'Executed controls are in `raw/scoring/controls.json`: native identity (AAR 1.0; per-CDR RMSD ~1e-14 Å), a fixed-seed scrambled-CDR negative (per-CDR AAR 0.00–0.33), and matched-input byte checks. The implemented E3/E5/E6 are reduced descriptors: E3 reports epitope contact count without native-contact retention, E5 reports aggregated backbone bond lengths without angles or per-CDR breakdown, and E6 checks framework edits and CDR length but not disulfide or pair-identity geometry; these limitations apply to every reported value.')
s+=('\n## Bookkeeping status\n\n'
    'The task-owned ledger holds the frozen plan, all five imported research returns, 64 finding dispositions and the review package, '
    'but its stage records remain blocked from an earlier scheduler-admission attempt and no stage could be validated through the ledger API. '
    'Ledger `check-complete` is therefore false. This is a bookkeeping limitation, not a claim of scientific closure: the ten generated models, '
    'scoring outputs, controls and reports are real files verified by the independent reviewer. No ledger state was fabricated.\n\n'
    'The older Task 18 `run_002` under MONOCLONAL_SUBAGENT targeted a different case (8FSJ) and was used only as code/method precedent; '
    'no 8FSJ result is counted in this 8TBQ run.\n')
p.write_text(s)
# update run.json limitations/outcome
cfg=json.loads((RES/'run.json').read_text())
cfg['limitations']+=['Ledger stage validation incomplete: stages blocked by scheduler-admission bookkeeping; check-complete=false; no fabricated ledger state.',
 'E3/E5/E6 implemented as reduced descriptors relative to frozen plan (no native-contact retention, no bond angles/per-CDR E5, no disulfide/pair-identity geometry in E6).',
 'WF-A seed 20261129 regenerated with chunk_size 16 after transient GPU OOM; sampling settings otherwise unchanged.']
cfg['controls']={'status':'executed','path':'raw/controls.json'}
cfg['review']={'chain':'antibody-specialist-v2 sa-0-56022557 -> monoclonal-research-coordinator sa-0-7241892d -> monoclonal-evidence-reviewer-v2 sa-0-9f581cad','leaf_record_sha256':'0291df84a5e08a8e13e745ef289a63a200e6aeb817a9f8d2a364317b9c3c550e','consequential_corrections':'executed controls; corrected drift/retry/endpoint/ledger disclosures'}
(RES/'run.json').write_text(json.dumps(cfg,indent=2)+'\n')
print('report and run.json corrected')
