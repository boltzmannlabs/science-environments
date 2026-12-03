import json, sqlite3, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
print('plan hash:', hashlib.sha256(json.dumps(plan,sort_keys=True,separators=(',',':')).encode()).hexdigest())
for s in plan['stages']:
    if s['id'] in ('S_boltz2_panel','S_boltz2_predict','S_boltz2_metrics'):
        print('==',s['id'],'kind',s['kind'],'outputs',[o['path'] for o in s['outputs']])
        print('  inputs',json.dumps(s['inputs']))
        print('  endpoints',s['required_endpoints'])
for e in plan['endpoints']:
    print('EP',e['id'],'|',e['control_id'])
    print('   def:', e['definition'] if isinstance(e['definition'],str) else json.dumps(e['definition'])[:200])
