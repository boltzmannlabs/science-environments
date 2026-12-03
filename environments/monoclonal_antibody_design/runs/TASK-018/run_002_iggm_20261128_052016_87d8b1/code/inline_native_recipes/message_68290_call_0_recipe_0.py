import pathlib, json, hashlib
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
p=RES/'report.md'; s=p.read_text()
s=s.replace('Ledger `check-complete` is therefore false.',
 'The genuine final result review returned through antibody-specialist-v2 (sa-0-56022557) → monoclonal-research-coordinator (sa-0-7241892d) → monoclonal-evidence-reviewer-v2 (sa-0-9f581cad) and is recorded in the ledger with its verified leaf-record hash. Ledger `check-complete` is nevertheless false.')
p.write_text(s)
cfg=json.loads((RES/'run.json').read_text())
cfg['artifacts']['report.md']={'path':'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/report.md','sha256':hashlib.sha256((RES/'report.md').read_bytes()).hexdigest()}
(RES/'run.json').write_text(json.dumps(cfg,indent=2)+'\n')
print('updated')
