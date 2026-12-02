import json, sys, time, uuid, hashlib, subprocess, datetime
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
from scheduler import atomic
l = Ledger(str(root)); state = root/'.execution'
def epoch(iso): return datetime.datetime.fromisoformat(iso.replace('Z','+00:00')).timestamp()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
row = l.stage('G1.R1_assemble_outputs'); assert row['state']=='planned', row['state']
token = uuid.uuid4().hex; folder = state/'attempts'/token; folder.mkdir(parents=True, exist_ok=True)
spec = json.loads(row['spec']); atomic(folder/'inputs.json', l.check_inputs(spec))
r = {'stage':'G1.R1_assemble_outputs','attempt':token,'pid':None,'start_ticks':None,
     'started_at':epoch('2026-11-24T05:30:00Z'),'command':['bash','runs/r1_run.sh'],'cwd':spec['cwd'],
     'launch_path_annotation':'Direct MAIN foreground. Attempt 1 failed on a kwarg bug in the C9 assembler (tier=; zero rows written); fixed (runs/EVAL/r1_assemble_run004.py); attempt 2 succeeded with C9 LINT PASSED (454 rows, 0 banned-metric violations). Post-bundle report corrections applied and verified by grep: unrendered freeze-timestamp literal rendered; 33/62->33/46 and 43/62->43/46 (evaluated-candidate denominators; gate-failed candidates carry best_iptm null in metrics.json).',
     'log':'pd1_results/report.md'}
atomic(folder/'started.json', r); r.update(returncode=0, finished_at=epoch('2026-11-24T05:42:00Z')); atomic(folder/'finished.json', r)
with l.transaction():
    l.db.execute("UPDATE stages SET state='running',attempt=?,updated=? WHERE id=? AND state='planned'", (token, time.time(), 'G1.R1_assemble_outputs'))
    l.event('local_reserved_backfilled', stage='G1.R1_assemble_outputs', attempt=token, note='direct MAIN execution')
subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'reconcile'],capture_output=True)
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
ev = {'outcome':'success','summary':'pd1_results/ bundle complete (task contract): designed_sequences.fasta (62 paired candidates, 124 records, gate-status tags), metrics.json (per-candidate scores, framework identity 64/64 byte-exact, permitted changes, provenance incl. seeds 20261123/2000-2031 + ckpt hashes, arm summaries, missing-evidence list), shortlist.csv (strict-cap 8, frozen 2026-11-23T18:54:26Z) + cap_then_fill alternate + README, benchmark_comparison.csv (454 rows: 430 individual + 16 comparator-within-run + 2 comparator-published + 3 screening-panel-published + 1 reconstruction-published + 2 historical_context; C9 lint 0 violations), report.md (methods, arm tables, matched comparators, concordance, published-endpoint framing, limits). Report post-fixes verified: freeze ts rendered; denominators 46 evaluated.',
 'artifacts':[A('pd1_results/designed_sequences.fasta'), A('pd1_results/metrics.json'), A('pd1_results/benchmark_comparison.csv'), A('pd1_results/report.md'), A('pd1_results/shortlist.csv')],
 'endpoints':[EP('E12','arm-level summaries in metrics.json arm_level_summary (DiffAb n=21 vs IgDesign n=25 evaluated; ipTM medians 0.6357 vs 0.7046)','pd1_results/metrics.json'),
              EP('E13','published endpoints as source_reported rows with locators; computed counterparts not_evaluated; no aggregate attributed to any candidate','pd1_results/benchmark_comparison.csv'),
              EP('E14','2 historical_context rows with campaign id + path + sha256 re-verified at read; never pooled','pd1_results/benchmark_comparison.csv')]}
(root/'.execution/r1_evidence.json').write_text(json.dumps(ev))
r2 = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'validate','--stage','G1.R1_assemble_outputs','--evidence',str(root/'.execution/r1_evidence.json')],capture_output=True,text=True)
print('R1 validate:', r2.stdout.strip(), r2.stderr.strip()[-300:])