import json, hashlib, csv
from pathlib import Path
R = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
# 1) verify frozen task-root report.md has NO 8/8 claim (must stay untouched)
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
frozen = (root/'pd1_results/report.md').read_text()
print('frozen report contains "8/8":', '8/8' in frozen, '| contains "7/8":', '7/8' in frozen)
envrep = (R/'report.md').read_text()
print('env-repo report identical to frozen:', envrep == frozen)
# 2) correct amendable env-repo run.json
rj = json.load(open(R/'run.json'))
old = rj['outcome']['refinement_best_of_15_range']
rj['outcome']['refinement_best_of_15_range'] = '0.65-0.8236 (7/8 shortlist above matched H965 0.6537; w3_diffab_010 0.6500 below — reviewer ERR004-REFINE-05)'
(R/'run.json').write_text(json.dumps(rj, indent=1)+'\n')
print('run.json corrected:', old, '->', rj['outcome']['refinement_best_of_15_range'])
# 3) refresh inventories (run.json bytes changed)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
S = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
arts = [{'path': str(p.relative_to(S.parents[2])), 'role': 'result', 'bytes': p.stat().st_size, 'sha256': sha(p)}
        for p in sorted(R.rglob('*')) if p.is_file()]
with open(S/'inputs'/'saved_artifacts.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['path','role','bytes','sha256']); w.writeheader(); w.writerows(arts)
files = [{'path': str(p.relative_to(S.parents[2])), 'bytes': p.stat().st_size, 'sha256': sha(p)}
         for base in [S, R] for p in sorted(base.rglob('*')) if p.is_file()]
with open(S/'inputs'/'execution_records'/'run_files.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(files)
# 4) append final log entry
log = S/'logs'/'agent_scientist_log.md'
t = log.read_text()
t += ("- 2026-11-24: Final result review completed through the named hierarchy (antibody-specialist-v2 sa-0-5d45d2fb -> coordinator sa-0-bcd232b4 -> reviewer sa-0-0a38959b, phase=result_review): verdict accept_with_notes, 14 findings, 0 blockers. "
      "Two warnings dispositioned: ERR004-REFINE-05 (7/8 above H965, not 8/8 — env-repo run.json wording corrected here; frozen task-root deliverables carried no such claim) and ERR004-HIST-09 (one historical_context locator path transposed: actual dir is new_agent_scienece_env; additive errata recorded in ledger, no CSV regeneration per reviewer). record-review recorded.\n")
log.write_text(t)
print('log appended; inventories refreshed')