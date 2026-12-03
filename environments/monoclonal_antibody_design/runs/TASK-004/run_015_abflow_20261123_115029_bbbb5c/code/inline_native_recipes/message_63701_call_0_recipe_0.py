import json, hashlib, subprocess
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=json.load(open(R+'/execution/plan_final.json'))
defs={e['id']:e for e in p['endpoints']}
un='no valid candidate-specific full-atom structure (all 32 injected CSP folds collapsed; WF4-B co-design also geometrically invalid); value not zeroed'
def ep(i,status,val=None,reason=None):
    d={'id':i,'status':status,'definition':defs[i].get('definition',''),'control_id':defs[i].get('control_id'),'evidence_path':'runs/s9_eval/metrics.json'}
    if val is not None: d['value']=val
    if reason: d['reason']=reason
    return d
EPS=[ep('EP1_AAR','computed',0.2665),ep('EP2_CAAR','computed',0.1667)]+[ep(x,'negative',None,un) for x in ('EP3a','EP3b','EP3c','EP4_TM','EP5_allatom','EP6_DockQ','EP7_contacts_clashes')]+[ep('EP8_constraint','computed',0),ep('EP9_integrity','computed',1)]
confs={
 'r-s0-intake-v2':('success','S0 intake verified: freeze d69b49f9, shortlist 4038cfb, fasta 7834141d, recovery 6cf873b6; 32 ids/20 unique/19-res/WITHHELD',[]),
 'r-s1-injection-v2':('success','S1 injection: 32 injected full-atom complexes, 0 failures, only H3 residue names changed',[]),
 'r-s2-fold-v2':('negative','32 CSP folds executed under locks; all have collapsed H3 (7 bonds <2.5 A each, min 0.07 A); negative preserved',[]),
 'r-s2-codesign-v2':('negative','WF4-B co-design on leakage-free bridge: one valid H3 sequence but invalid geometry (1.47/35.42 A bonds); negative preserved',[]),
 'r-s3-identity-v2':('negative','Identity/geometric distinctness gate: chains/H3/sidechains present, median RMSD 0.569 A, but all 32 folds physically invalid; excluded',[]),
 'r-s4-endpoints-v2':('success','Sequence endpoints computed (AAR 0.2665, CAAR 0.1667); structural/interface endpoints UNAVAILABLE with explicit geometric reasons; definitions frozen pre-outcome',EPS),
 'r-s5-package-v2':('success','Recovery report, comparison, metrics and versioned manifest packaged; honest PARTIAL framing',[]) }
for s in p['stages']:
    sid=s['id']; oc,summary,eps=confs[sid]
    arts=[{'path':a['path'],'sha256':sha(R+'/'+a['path'])} for a in s['outputs'] if a['path'] in [o['path'] for o in s['outputs']]]
    ev={'outcome':oc,'summary':summary,'artifacts':arts,'endpoints':eps}
    json.dump(ev,open(R+'/execution/v2_ev_'+sid+'.json','w'))
    r=subprocess.run(['python3',L,'--root',R,'validate','--stage',sid,'--evidence','execution/v2_ev_'+sid+'.json'],capture_output=True,text=True,cwd=R)
    print(sid,'->',(r.stdout.strip() or r.stderr.strip()[-160:]))
