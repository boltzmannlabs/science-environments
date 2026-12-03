import json, sqlite3
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3'); con.row_factory=sqlite3.Row
s=json.loads(con.execute("select spec from stages where id='S_predictor_qualify_v1'").fetchone()[0])
print('workflow',s['workflow'],'operation',s['operation'],'eps',s['required_endpoints'])
p=REC+'/.execution/replacement_package_v2.json'
d=json.load(open(p)); d['workflow']=s['workflow']; d['operation']=s['operation']; d['required_endpoints']=s['required_endpoints']
json.dump(d,open(p,'w'),indent=2)
print('fixed')
