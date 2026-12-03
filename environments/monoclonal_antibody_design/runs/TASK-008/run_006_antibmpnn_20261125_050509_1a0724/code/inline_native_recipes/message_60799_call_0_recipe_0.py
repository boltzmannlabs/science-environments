from pathlib import Path
import json, hashlib
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
OUT=ROOT/'egfr_results'
def sh(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
files=['designed_sequences.fasta','shortlist.csv','benchmark_comparison.csv','reference_comparison.csv','report.md']
ev2={
 'outcome':'success',
 'summary':'Assembled the six-file antibody_design_bundle under egfr_results/ using corrected reference sequence and E12 values. Six eligible nonduplicate CDR-only candidates ranked; matched reference/candidate comparison and published-vs-executed benchmark scope recorded; report states the s14 single clash and the honest negative interface result; no affinity/inhibition claim made.',
 'artifacts':[{'path':'egfr_results/'+f,'sha256':sh(OUT/f)} for f in files],
 'endpoints':[],
}
json.dump(ev2,open(ROOT/'.execution/evidence_bundle.json','w'),indent=2)
from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
o=terminal(f'{PY} {LEDGER} --root {ROOT} validate --stage bundle --evidence {ROOT}/.execution/evidence_bundle.json')
print('validate bundle:',o['output'][:500])
o=terminal(f'{PY} {LEDGER} --root {ROOT} check-complete')
cc=json.loads(o['output'])
print('check-complete:',json.dumps(cc,indent=1)[:900])
