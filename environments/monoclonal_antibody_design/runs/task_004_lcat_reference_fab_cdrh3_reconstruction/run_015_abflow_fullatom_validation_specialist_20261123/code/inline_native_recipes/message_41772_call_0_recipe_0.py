import json, sqlite3
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
existing={r[0] for r in con.execute("SELECT id FROM findings")}
print('existing:',sorted(existing))
nativemap={'antigen_researcher_v2.research.json':'sa-0-a4dc06ae',
 'monoclonal_benchmark_analyst.research.json':'sa-0-2c0ac4c3',
 'antibody_workflow_scientist_v2.research.json':'sa-0-de7d1ec4',
 'antibody_tool_scout_v2.eval_coverage_followup.json':'sa-0-8fb73b52',
 'monoclonal_evidence_reviewer_v2.preflight_review.json':'sa-0-6cbc330e'}
for fn,nid in nativemap.items():
    d=json.load(open(R+'/research/ledger_imports/'+fn))
    fids=[f['finding_id'] for f in d['findings']]
    clash=[f for f in fids if f in existing]
    print(fn.split('.')[0], nid, 'findings:',len(fids), 'collisions:',clash)
    d['native_run_id']=nid
    json.dump(d,open(R+'/research/ledger_imports/'+fn,'w'),indent=1)
print('rewritten with native ids')
