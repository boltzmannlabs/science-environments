import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
ev = {'outcome':'success',
 'summary':'Postprocess-only v2 of the deliverable bundle (canonical names reused via runtime archive of the R1-validated bytes incl. report fixes). pd1_results/ holds designed_sequences.fasta (124 records / 62 pairs), metrics.json (62 candidates + 2 comparators, provenance, arm summaries, missing evidence), shortlist set (strict-cap 8 canonical + v2 + cap_then_fill + README), benchmark_comparison.csv (454 rows, 6 classes, 0 lint violations), report.md (freeze ts rendered; 33/46 evaluated denominators).',
 'artifacts':[A('pd1_results/designed_sequences.fasta'), A('pd1_results/metrics.json'), A('pd1_results/benchmark_comparison.csv'), A('pd1_results/report.md'), A('pd1_results/shortlist.csv'), A('pd1_results/shortlist_v2.csv')],
 'endpoints':[EP('E12','arm-level summaries in metrics.json (DiffAb n=21 vs IgDesign n=25 evaluated; ipTM medians 0.6357 vs 0.7046)','pd1_results/metrics.json'),
              EP('E13','published endpoints source_reported with locators; computed counterparts not_evaluated; no aggregate attributed to any candidate','pd1_results/benchmark_comparison.csv'),
              EP('E14','2 historical_context rows with campaign id + path + sha256 verified at read; never pooled','pd1_results/benchmark_comparison.csv')]}
p = root/'.execution/r1v2_evidence.json'; p.write_text(json.dumps(ev))
r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage','G1.R1_assemble_outputs_v2','--evidence',str(p)],capture_output=True,text=True)
print('R1v2:', r.stdout.strip(), r.stderr.strip()[-250:])
r = subprocess.run(['python3',L,'--root',str(root),'check-complete'],capture_output=True,text=True)
print('check-complete:', r.stdout.strip())