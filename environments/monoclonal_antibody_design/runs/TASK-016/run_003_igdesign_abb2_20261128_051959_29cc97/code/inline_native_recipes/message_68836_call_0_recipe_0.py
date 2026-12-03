import json,hashlib
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
d=json.loads(c.execute("select spec from stages where id='S4_scrmsd_package_r2'").fetchone()[0])
d['id']='S4_scrmsd_package_r3'
# canonical outputs: metrics/benchmark/shortlist/report + scrmsd_all.json
d['outputs']=[{'path':'tslp_results/metrics.json'},{'path':'tslp_results/benchmark_comparison.csv'},
              {'path':'tslp_results/shortlist.csv'},{'path':'tslp_results/report.md'},
              {'path':'raw/scrmsd_all.json'}]
# add designed_sequences as 6th output? replacement must retain count 5; make report slot include fasta evidence instead.
d['parameters']['driver_revision']='canonical deliverable names; no new science'
f=f'{RUN}/inputs/execution_records/replacement_{d["id"]}.json'
write_file(f,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S4_scrmsd_package_r2 --file {f} --reason "Republish already-validated final artifacts under the canonical required deliverable filenames; identical scientific content."')
print(r.get('exit_code'),r.get('output'))
