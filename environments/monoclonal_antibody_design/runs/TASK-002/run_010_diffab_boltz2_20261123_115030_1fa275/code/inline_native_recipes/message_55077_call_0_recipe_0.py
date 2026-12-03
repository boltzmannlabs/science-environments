import json,hashlib,sqlite3
led='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
# compute current plan/results snapshots directly from meta + stage rows
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
def identity(o): return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
plan=identity(json.loads(db.execute("SELECT value FROM meta WHERE key='plan'").fetchone()[0]))
rows=[dict(r) for r in db.execute('SELECT id,fingerprint,state,superseded_by,evidence FROM stages ORDER BY id')]
results=identity(rows)
print('plan:',plan[:8],'results:',results[:8])
src=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/result_review_task2_run004.json'))
rec=dict(src)
rec['run_id']=src['leaf_reviewer_run_id']  # sa-0-9f4edbd4 authentic native leaf
rec['plan_sha256']=plan
rec['results_sha256']=results
rec['artifacts']=[{'path':'/home/boltzmann10/MONOCLONAL_SUBAGENT/result_review_task2_run004.json','sha256':'db1065e78a040d23fe326e86286b278fa5689e2aae90680d8a5fe5471e3fe566'}]
rec['unresolved_required']=False
# disposition notes
rec['dispositions']={
 'rv-04':'documentation-level naming residual; true 0/16 failure preserved in ..._recomputed.json (366a7724…), verified by reviewer; not measurement-invalidating',
 'rv-10':'corrected: stale H5 digest replaced in execution/S06R/evidence.json line 43 with verified digest 29361f5c…cec9f; original archived as evidence.json.pre_rv10_correction (6feee755…). E4 value 2.05 A and all file hashes unaffected',
 'coord-01':'coordinator consolidated 13 findings unchanged; no new defects',
 'coord-02':'transport vs science completion separation verified; no action'}
json.dump(rec,open('reviews/run_004/result_review_ledger_record.json','w'),indent=2)
print('record written')
