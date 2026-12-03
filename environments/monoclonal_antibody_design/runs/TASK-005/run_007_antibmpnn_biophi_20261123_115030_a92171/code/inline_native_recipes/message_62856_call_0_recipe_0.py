import json, subprocess, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
p=REC/'research/recovery_plan.json'; plan=json.loads(p.read_text())

def sha(x): return hashlib.sha256(Path(x).read_bytes()).hexdigest()
task_file="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement.md"
def inp(path,role): return {'path':path,'sha256':sha(path),'role':role}
def stage(sid,label,operation,tool,deps=(),inputs=None,outputs=None,eps=()):
    return {'id':sid,'workflow':'wf-recovery-bm05','operation':operation,'tool':tool,'version':'1',
            'inputs':inputs or [inp(task_file,'authoritative_task')],'parameters':{'stage_label':label},
            'depends_on':list(deps),'outputs':outputs or [],'required_endpoints':list(eps),'kind':'manual'}

# helper to add from_stage deps automatically for each stage that has from_stage inputs
for s in plan['stages']:
    for a in s['inputs']:
        if a.get('from_stage') and a['from_stage'] not in s['depends_on']:
            s['depends_on'].append(a['from_stage'])

# append missing conceptual stages (label-only, no outputs needed beyond a record; give each a distinct output)
RUN=REC/'run_001_antibmpnn_interface_refinement'
extra=[
 stage('BM05-02','BM05-02','reassess BioPhi route availability','BioPhi-OASis-1.0.11',['accessibility'],
       [inp(str(RUN/'inputs/prep_gate.json'),'prepgate')],[{'path':'results/route_reassessment.json'}],[]),
 stage('BM05-03','BM05-03','record paper-Mut1 geometry blocker','MAIN-record',['structure_prep'],
       [inp(str(ORIG/'results/structures/CTRL-MUT1_complex.pdb'),'mut1_pdb')],[{'path':'results/mut1_geometry_blocker.json'}],['EP-RC-03']),
 stage('BM05-04','BM05-04','record MD/glycan protocol differences','MAIN-record',['stability'],
       [inp(str(ORIG/'results/metrics.json'),'prior_metrics')],[{'path':'results/md_glycan_protocol_blocker.json'}],['EP-RC-04']),
 stage('interpretation','interpretation','synthesize source vs local interpretation','MAIN-interpret',['paper_comparison','matched_local_comparison'],
       [{'path':'results/paper_comparison.json','from_stage':'paper_comparison'},{'path':'results/matched_local_preserved.json','from_stage':'matched_local_comparison'}],
       [{'path':'results/interpretation.json'}],[]),
]
# fix interpretation deps from from_stage
for s in extra:
    for a in s['inputs']:
        if a.get('from_stage') and a['from_stage'] not in s['depends_on']: s['depends_on'].append(a['from_stage'])
# comparability_labels should depend on new BM05-03/04 and interpretation
for s in plan['stages']:
    if s['id']=='comparability_labels':
        for d in ('BM05-03','BM05-04','interpretation'):
            if d not in s['depends_on']: s['depends_on'].append(d)
plan['stages'].extend(extra)
p.write_text(json.dumps(plan,indent=1))
ids={s['id'] for s in plan['stages']}
fl=set()
for e in json.loads((REC/'native_returns/manifest.json').read_text()):
    try: rec=json.loads((REC/e['path']).read_text())
    except Exception: continue
    for f in rec.get('findings',[]): fl.update(f.get('affected_stages',[]) or [])
print("total stages:",len(plan['stages']),"labels uncovered:",sorted(fl-ids))
r=subprocess.run([Py,Ledger,"--root",str(REC),"import-plan","--file",str(p)],capture_output=True,text=True)
print("import-plan rc:",r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:300])