import json, pathlib, hashlib, subprocess, shutil
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
import sqlite3
c=sqlite3.connect(V/'.execution/ledger.sqlite3'); old=json.loads(c.execute("select spec from stages where id='PACK'").fetchone()[0])
vd=V/'results_v2'/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
vd.mkdir(parents=True,exist_ok=True)
files=['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
src=V/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
for f in files: shutil.copy2(src/f,vd/f)
new=dict(old); new['id']='PACK_V3'; new['version']='v1+corrected_narrative_versioned'
new['outputs']=[{'path':str(vd/f),'role':f} for f in files]
pf=V/'research/stage_PACK_V3.json'; pf.write_text(json.dumps(new,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V),'replace-stage','--stage','PACK','--file',str(pf),
 '--reason','Documentation correction after NEWREV-02/07 with versioned output paths; prior canonical bytes no longer available for archive, so no canonical reuse attempted; scientific values unchanged.'],capture_output=True,text=True)
print('replace',r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:150])
# validate
ev={'outcome':'success','summary':'Corrected documentation bundle in versioned paths; scientific values unchanged',
 'endpoints':[],'artifacts':[{'path':str(vd/f),'sha256':sha(vd/f)} for f in files]}
pf2=V/'research/evidence_v2_PACK_V3.json'; pf2.write_text(json.dumps(ev,indent=2)+'\n')
r2=subprocess.run(['python3',LED,'--root',str(V),'validate','--stage','PACK_V3','--evidence',str(pf2)],capture_output=True,text=True)
print('validate',r2.returncode,r2.stdout.strip()[:250],r2.stderr.strip()[:150])
