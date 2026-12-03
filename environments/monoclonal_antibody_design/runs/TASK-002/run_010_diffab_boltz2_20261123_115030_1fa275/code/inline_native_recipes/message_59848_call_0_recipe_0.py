import sqlite3, json, hashlib
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
def ident(p):
    marks=[]
    for a in (p.get('artifacts') or []):
        marks.append((a.get('path','').split('/')[-1], a.get('sha256')))
    return (p.get('worker'),p.get('phase'),sorted(marks))
new_records={
 'antigen-researcher-v2':('sa-0-b4dae9d9','research/antigen_researcher/antigen_reaffirmation_closure_v1.json'),
 'monoclonal-benchmark-analyst':('sa-1-b54008b4','pdl1_results/benchmark_reaffirmation_closure_v1.json'),
 'antibody-tool-scout-v2':('sa-2-164c0eab','research/tool_scout_reaffirmation_closure_v1.json'),
}
for worker,(newid,path) in new_records.items():
    d=json.load(open(path))
    print('===',worker,'=== new record keys:',list(d.keys())[:14])
    print('  new record native_run_id:',d.get('native_run_id'),'worker:',d.get('worker'),'phase:',d.get('phase'))
    print('  new record artifacts:',[(a.get('path','').split('/')[-1],a.get('sha256','')[:10]) for a in (d.get('artifacts') or [])][:8])
