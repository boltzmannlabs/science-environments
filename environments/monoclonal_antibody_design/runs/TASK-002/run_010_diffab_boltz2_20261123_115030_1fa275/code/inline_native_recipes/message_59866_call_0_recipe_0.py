import sqlite3, json, sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger as L
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
migs=[
 ('task2_subagent_research_20261123','sa-0-b4dae9d9','antigen-researcher-v2',
  'Legacy logical alias re-keyed to authentic fresh native receipt sa-0-b4dae9d9 (antigen-researcher-v2, delivered, parent sa-0-b3011445). Original frozen payload bytes preserved; findings AG-001..012 unchanged; original spillover envelope pruned. Verified reaffirmation record research/antigen_researcher/antigen_reaffirmation_closure_v1.json sha260ccb8.'),
 ('sa-1-a4ec29c2','sa-1-b54008b4','monoclonal-benchmark-analyst',
  'Original benchmark-analyst receipt sa-1-a4ec29c2 had no parseable delivered envelope (pruned spillover). Re-keyed to authentic fresh native receipt sa-1-b54008b4 (delivered, parent sa-0-b3011445). Original frozen payload bytes preserved; findings BA-01..08 unchanged; verified reaffirmation pdl1_results/benchmark_reaffirmation_closure_v1.json sha25a7fdc9.'),
 ('sa-2-d1ae6ee6','sa-2-164c0eab','antibody-tool-scout-v2',
  'Legacy tool-scout receipt sa-2-d1ae6ee6 had no parseable delivered envelope. Re-keyed to authentic fresh native receipt sa-2-164c0eab (delivered, parent sa-0-b3011445). Original frozen payload bytes preserved; findings TS-01..10/TS2-01..08 unchanged; verified reaffirmation research/tool_scout_reaffirmation_closure_v1.json shaed49303.'),
]
for alias,native,worker,reason in migs:
    row=db.execute('SELECT payload FROM returns WHERE run_id=?',(alias,)).fetchone()
    p=json.loads(row['payload'])
    assert p['worker']==worker, (alias,p['worker'],worker)
    exp=L.identity(p)
    obj={'alias_run_id':alias,'native_run_id':native,'expected_payload_sha256':exp,'reason':reason}
    fn=f'plan/migrations/migrate_{alias.replace("/","_")}_to_{native}.json'
    json.dump(obj,open(fn,'w'),indent=2)
    print(fn,'| expected_sha=',exp[:16],'| worker=',worker,'| phase=',p['phase'])
