import json,hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
eps={e['id']:e for e in json.load(open(R+'/inputs/execution_records/plan.json'))['endpoints']}
def a(p): return {'path':f'{R}/{p}','sha256':hashlib.sha256(open(f'{R}/{p}','rb').read()).hexdigest()}
def ep(eid,path,val): return {'id':eid,'status':'computed','definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'value':val,'evidence_path':path}
outs=['tslp_results/metrics_r4.json','tslp_results/benchmark_comparison_r4.csv','tslp_results/shortlist_r4.csv','tslp_results/report_r4.md','raw/scrmsd_all_r4.json']
extra=['tslp_results/designed_sequences.fasta','tslp_results/shortlist.csv','tslp_results/metrics.json','tslp_results/benchmark_comparison.csv','tslp_results/report.md']
ev={'outcome':'success','summary':'Final packaging: scRMSD, ranked shortlist, benchmark comparison and report from validated measurements; canonical deliverables published.',
 'artifacts':[a(p) for p in outs+extra],
 'endpoints':[ep('scrmsd','raw/scrmsd_all_r4.json',0.766),ep('shortlist','tslp_results/shortlist_r4.csv',10),ep('benchcmp','tslp_results/benchmark_comparison_r4.csv',22)]}
open(R+'/inputs/execution_records/evidence_S4_r4.json','w').write(json.dumps(ev,indent=2))
