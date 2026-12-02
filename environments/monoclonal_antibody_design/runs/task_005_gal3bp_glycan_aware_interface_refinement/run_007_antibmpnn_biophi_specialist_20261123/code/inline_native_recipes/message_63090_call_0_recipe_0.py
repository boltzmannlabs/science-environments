import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan.json').read_text())
endpoints_def={e['id']:e for e in plan['endpoints']}

def get_spec(sid): return next(s for s in plan['stages'] if s['id']==sid)
# Replacement 1: benchmark_comparison -> benchmark_comparison_canonical, outputs at canonical paths
old=get_spec('benchmark_comparison')
rep1=json.loads(json.dumps(old)); rep1['id']='benchmark_comparison_canonical'
rep1['depends_on']=['sequence_quality','comparability_labels','evaluation']
rep1['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/results/humanness_panel.csv','from_stage':'sequence_quality','role':'humanness'},
                {'path':'run_001_antibmpnn_interface_refinement/results/comparability_labels.json','from_stage':'comparability_labels','role':'labels'}]
rep1['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/benchmark_comparison.csv'},
                 {'path':'run_001_antibmpnn_interface_refinement/metrics.json'},
                 {'path':'run_001_antibmpnn_interface_refinement/shortlist.csv'}]
rp=REC/'research/rep_benchmark_comparison_canonical.json'; rp.write_text(json.dumps(rep1,indent=1))
r=run('replace-stage','--stage','benchmark_comparison','--file',str(rp),'--reason','versioned replacement: declare canonical run_001 deliverable paths with byte-identical validated content')
print('replace1',r.returncode,r.stdout.strip()[:200])
# Replacement 2: verification -> verification_canonical (include all 5 deliverables as outputs)
oldv=get_spec('verification'); repv=json.loads(json.dumps(oldv)); repv['id']='verification_canonical'
repv['depends_on']=['benchmark_comparison_canonical']
repv['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/benchmark_comparison.csv','from_stage':'benchmark_comparison_canonical','role':'comparison'}]
repv['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/designed_sequences.fasta'},
                 {'path':'run_001_antibmpnn_interface_refinement/metrics.json'},
                 {'path':'run_001_antibmpnn_interface_refinement/shortlist.csv'},
                 {'path':'run_001_antibmpnn_interface_refinement/benchmark_comparison.csv'},
                 {'path':'run_001_antibmpnn_interface_refinement/report.md'}]
rp2=REC/'research/rep_verification_canonical.json'; rp2.write_text(json.dumps(repv,indent=1))
r=run('replace-stage','--stage','verification','--file',str(rp2),'--reason','versioned replacement: validate all five canonical deliverables at exact required paths')
print('replace2',r.returncode,r.stdout.strip()[:200])
# Replacement 3: benchmark_recovery -> benchmark_recovery_canonical (report at canonical path)
oldb=get_spec('benchmark_recovery'); repb=json.loads(json.dumps(oldb)); repb['id']='benchmark_recovery_canonical'
repb['depends_on']=['verification_canonical']
repb['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/verification_placeholder','role':'none'}]  # will fail artifact check; use real file
repb['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/benchmark_comparison.csv','role':'comparison'}]
repb['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/report.md'}]
rp3=REC/'research/rep_benchmark_recovery_canonical.json'; rp3.write_text(json.dumps(repb,indent=1))
r=run('replace-stage','--stage','benchmark_recovery','--file',str(rp3),'--reason','versioned replacement: canonical report path')
print('replace3',r.returncode,r.stdout.strip()[:200])