import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
task_file="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement.md"
required=['run_001_antibmpnn_interface_refinement/'+n for n in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md']]
cmd=[Py,Ledger,"--root",str(REC),"init","--task-id","task_005_gal3bp_glycan_aware_interface_refinement_recovery","--task-file",task_file]
for o in required: cmd+=['--required-output',o]
r=subprocess.run(cmd,capture_output=True,text=True); print("init:",r.returncode,r.stdout.strip()[:200])
# import plan from previous but fix output paths for packaging stages to canonical
plan=json.loads((REC/'research/recovery_plan.json').read_text())
for s in plan['stages']:
    if s['id']=='benchmark_comparison':
        s['outputs']=[{'path':f'run_001_antibmpnn_interface_refinement/{n}'} for n in ['benchmark_comparison.csv','metrics.json','shortlist.csv']]
    elif s['id']=='benchmark_recovery':
        s['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/report.md'}]
    elif s['id']=='verification':
        s['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/designed_sequences.fasta'},
                      {'path':'run_001_antibmpnn_interface_refinement/verification.json'}]
# verification originally 1 output -> must match count; set 1 output: verification.json in run dir; designed_sequences covered by benchmark_comparison? no.
# Assign designed_sequences.fasta as extra output of benchmark_comparison stage (4 outputs) - but each stage output count is only checked at replace, not import_plan; import_plan allows any count.
for s in plan['stages']:
    if s['id']=='benchmark_comparison':
        s['outputs'].append({'path':'run_001_antibmpnn_interface_refinement/designed_sequences.fasta'})
    if s['id']=='verification':
        s['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/verification.json'}]
pp=REC/'research/recovery_plan_v2.json'; pp.write_text(json.dumps(plan,indent=1))
r=run('import-plan','--file',str(pp)); print("import-plan:",r.returncode,r.stdout.strip()[:200],r.stderr.strip()[:200])
# import the four leaf returns (same files)
for e in json.loads((REC/'native_returns/manifest.json').read_text()):
    if e['worker']=='monoclonal-research-coordinator': continue
    p=REC/'research'/f'import_{e["run_id"]}.json'
    if not p.exists(): print("missing import file",p); continue
    r=run('import-return','--file',str(p)); print("import",e['worker'],r.returncode,r.stdout.strip()[:100])