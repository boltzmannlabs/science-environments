import json, hashlib, sqlite3
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
# predictor_qualify stage has no required endpoints; validate with artifacts only
ev={'outcome':'success','summary':'ABodyBuilder2/ImmuneBuilder 1.2 qualified with cached weights, GPU torch, frozen protocol recorded before any outcome inspection.',
    'artifacts':[{'path':'il17a_results/predictor_qualification_v1.json','sha256':sha(REC+'/il17a_results/predictor_qualification_v1.json')}],
    'endpoints':[]}
json.dump(ev,open(REC+'/.execution/evidence_predictor_qualify_v1.json','w'),indent=2)
print('written')
