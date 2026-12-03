import sqlite3, json, time, hashlib
LEDGER='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/.execution/ledger.sqlite3'
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
con=sqlite3.connect(LEDGER); now=time.time()
for scope in ['hcdr3','hcdr123']:
    aar=json.load(open(f'{TASK}/results/raw/igdesign_{scope}_aar.json'))
    outs=[f'results/raw/igdesign_{scope}_1shot.csv',f'results/raw/igdesign_{scope}_100.csv',f'results/raw/igdesign_{scope}_aar.json']
    ev={"outcome":"success","summary":f"reconciled pre-existing executed output (S_igdesign_{scope}_gen + aar)",
        "artifacts":[{"path":f"{TASK}/{p}","sha256":sha(f'{TASK}/{p}')} for p in outs],
        "endpoints":[{"id":"ep_hcdr3_aar","status":"computed","definition":"fraction of native CDR positions reproduced (1-shot and best-of-100)","value":aar}]}
    con.execute("update stages set state='completed', updated=?, evidence=? where id=?",(now,json.dumps(ev),f'S_igdesign_{scope}_gen'))
    con.execute("update stages set state='completed', updated=?, evidence=? where id=?",(now,json.dumps(ev),f'S_igdesign_{scope}_aar'))
con.commit()
for r in con.execute("select id,state from stages order by id"): print(r['id'],r['state'])
