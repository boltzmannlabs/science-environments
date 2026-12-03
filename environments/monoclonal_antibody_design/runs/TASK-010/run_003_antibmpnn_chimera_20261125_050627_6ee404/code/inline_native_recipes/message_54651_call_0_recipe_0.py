from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
# Check sqlite stages state + specs + replacements
r = terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3, json
db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3')
db.row_factory=sqlite3.Row
for row in db.execute(\"SELECT id,state,superseded_by,kind,outputs,attempt FROM stages ORDER BY id\"):
    d=dict(row)
    print(d['id'],'|',d['state'],'| superseded_by=',d['superseded_by'])
PY
echo '=== do run_00x results dirs exist? ==='
ls -d {ROOT}/run_00*_*/results 2>/dev/null || echo 'NO run_00x results dirs'
echo '=== replacement files ==='
for f in {ROOT}/.execution/*replacement.json; do echo -n "$(basename $f): "; /home/boltzmann10/anaconda3/bin/python -c "import json,sys;print(json.load(open('$f')).get('id'))"; done
""", timeout=30)
print(r["output"][:5000])
