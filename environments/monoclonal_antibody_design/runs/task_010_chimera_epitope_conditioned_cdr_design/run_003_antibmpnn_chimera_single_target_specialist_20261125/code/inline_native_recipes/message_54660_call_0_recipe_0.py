from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3, json
db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
print('columns:', [c[1] for c in db.execute('PRAGMA table_info(stages)')])
for row in db.execute(\"SELECT id,state,superseded_by,attempt,spec FROM stages ORDER BY id\"):
    d=dict(row); spec=json.loads(d['spec'])
    print(d['id'],'|',d['state'],'|sup=',d['superseded_by'],'|kind=',spec.get('kind'),'|outs=',len(spec.get('outputs',[])))
PY
echo '=== details of key replacement specs ==='
for f in w2s2_replacement.json w2s3_replacement.json; do echo "--- $f ---"; /home/boltzmann10/anaconda3/bin/python -c "
import json;d=json.load(open('{ROOT}/.execution/$f'));print('id',d['id'],'outputs',[o['path'] for o in d['outputs']],'req_eps',d['required_endpoints'])"; done
""", timeout=30)
print(r["output"][:5000])
