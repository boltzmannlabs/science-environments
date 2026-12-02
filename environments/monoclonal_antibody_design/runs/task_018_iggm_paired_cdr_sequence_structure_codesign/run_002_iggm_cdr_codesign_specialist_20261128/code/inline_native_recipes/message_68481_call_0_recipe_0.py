import json, pathlib, hashlib, subprocess
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
RES=V/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
files=['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
ev={'outcome':'success','summary':'Antibody design bundle assembled with run configuration, report, candidate/shortlist/sequence/metric tables and benchmark comparison',
    'endpoints':[],'artifacts':[{'path':str(RES/f),'sha256':sha(RES/f)} for f in files]+[
      {'path':str(V/'raw/scoring/controls.json'),'sha256':sha(V/'raw/scoring/controls.json')}]}
pf=V/'research/evidence_v2_PACK.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V),'validate','--stage','PACK','--evidence',str(pf)],capture_output=True,text=True)
print('PACK',r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:200])
print('=== check-complete ===')
r2=subprocess.run(['python3',LED,'--root',str(V),'check-complete'],capture_output=True,text=True)
print(r2.stdout.strip()[:2000])
