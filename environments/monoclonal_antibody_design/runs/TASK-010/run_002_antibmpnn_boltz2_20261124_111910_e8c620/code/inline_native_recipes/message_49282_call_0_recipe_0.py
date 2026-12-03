import json, subprocess
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
LEAD='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
# Build decision table: mostly 'incorporated' with stage mapping to come; for now record generic decisions where stages unknown -> use 'incorporated' with planned stage ids from plan we will import.
# First read full claims to classify. Print long texts for key findings.
import sqlite3
db=sqlite3.connect(root+'/.execution/ledger.sqlite3')
rows=db.execute("SELECT id,payload FROM findings").fetchall()
for fid,payload in rows:
    d=json.loads(payload)
    if fid in ('ANT-002','ANT-008','WF-001','WF-002','WF-003','BM-003','BM-007'):
        print('='*10, fid)
        print(d['claim'])
