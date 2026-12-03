import json,hashlib
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
# ensure canonical files exist with finalized content
import shutil
pairs=[('metrics_r2.json','metrics.json'),('benchmark_comparison_r2.csv','benchmark_comparison.csv'),
       ('shortlist_r2.csv','shortlist.csv'),('report_r2.md','report.md'),('scrmsd_all_r2.json','scrmsd_all.json')]
for src,dst in pairs: shutil.copyfile(f'{RUN}/tslp_results/{src}' if src.startswith(('metrics','benchmark','shortlist','report')) else f'{RUN}/raw/{src}',
                                      f'{RUN}/tslp_results/{dst}' if src.startswith(('metrics','benchmark','shortlist','report')) else f'{RUN}/raw/{dst}')
shutil.copyfile(f'{RUN}/tslp_results/designed_sequences_r3.fasta',f'{RUN}/tslp_results/designed_sequences.fasta')
r=terminal(f'python3 {LED} --root {RUN} invalidate --stage S4_scrmsd_package_r2 --reason "Canonical deliverable filenames must carry active validated evidence; retain versioned outputs and republish canonical names in a replacement packaging stage."')
print('invalidate',r.get('exit_code'),r.get('output'))
