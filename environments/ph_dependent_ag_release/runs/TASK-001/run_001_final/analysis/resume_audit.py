"""Non-destructive relocation/checkpoint audit; not production qualification."""
from pathlib import Path
import datetime, hashlib, json, os, re, shutil, subprocess
B=Path('.')
S=B/'src/TASK-001/run_001_final'
R=B/'runs/TASK-001/run_001_final/resume_audit_20261203'
Q=B/'results/TASK-001/run_001_final/equilibration/matched_cph_1ns'
R.mkdir(parents=True,exist_ok=False)
E=os.environ.copy(); E.pop('PYTHONPATH',None)
E.update(PYTHONNOUSERSITE='1',LD_LIBRARY_PATH='<python-env>/lib',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
G=S/'tooling/gromacs_cph_live_install/bin/gmx'
L=S/'tooling/experimental_cph_gamd_live/libcph_gamd_fixed_test.so'
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def run(args,directory,label,env=E):
    t=datetime.datetime.now(datetime.timezone.utc)
    p=subprocess.run(list(map(str,args)),cwd=directory,env=env,capture_output=True,text=True,timeout=180)
    (directory/(label+'.stdout.log')).write_text(p.stdout)
    (directory/(label+'.stderr.log')).write_text(p.stderr)
    return {'command':list(map(str,args)),'returncode':p.returncode,'elapsed_s':(datetime.datetime.now(datetime.timezone.utc)-t).total_seconds(),'stdout_log':str(directory/(label+'.stdout.log')),'stderr_log':str(directory/(label+'.stderr.log'))}
verification=json.loads((Q/'verification.json').read_text())
integrity=[]
for name,h in verification['artifact_sha256'].items():
    p=B/'results/TASK-001/run_001_final'/name
    integrity.append({'path':str(p),'expected_sha256':h,'actual_sha256':sha(p),'bytes':p.stat().st_size})
assert all(x['expected_sha256']==x['actual_sha256'] for x in integrity)
(R/'accepted_preparation_integrity.json').write_text(json.dumps(integrity,indent=2)+'\n')
policy={'scope':'Relocation startup check, 10 steps = 0.02 ps per pH from copies of verified accepted NPT checkpoints; fixed diagnostic bias only; not repeat equilibration, production, restart equivalence, titration calibration or adaptive GaMD qualification','unchanged_source':True,'physical_model_change':False,'diagnostic_bias_from':'existing cph_gamd_live_probe fixed test sidecar','append':False,'threads':1,'production_ns':0,'runtime_adaptations':['Scoped MKL LD_LIBRARY_PATH to existing local conda lib; no installation or binary replacement','-noappend writes separate native part files; prepared sources remain read-only']}
(R/'policy.json').write_text(json.dumps(policy,indent=2)+'\n')
records=[]
for ph in ['pH6.0','pH7.4']:
    W=R/ph;W.mkdir()
    source=Q/ph
    for name in ['npt.tpr','npt.cpt']:shutil.copy2(source/name,W/name)
    side=B/'runs/TASK-001/run_001_final/software_validation/cph_gamd_live_probe'/ph/'cph-gamd-fixed-test.in'
    shutil.copy2(side,W/side.name)
    source_hash={str(source/n):sha(source/n) for n in ['npt.tpr','npt.cpt']}
    rec={'pH':float(ph[2:]),'source_hashes':source_hash,'engine_sha256':sha(G),'overlay_sha256':sha(L),'commands':[]}
    rec['commands'].append(run([G,'dump','-cp','npt.cpt'],W,'checkpoint_dump'))
    rec['commands'].append(run([G,'convert-tpr','-s','npt.tpr','-extend','0.02','-o','relocation.tpr'],W,'extend'))
    if rec['commands'][-1]['returncode']==0:
        env=E.copy();env.update(LD_PRELOAD=str(L),SCI_CPH_GAMD_FIXED_TEST='1')
        rec['commands'].append(run([G,'mdrun','-s','relocation.tpr','-cpi','npt.cpt','-deffnm','relocation','-noappend','-ntmpi','1','-ntomp','1','-pin','off','-reprod','-notunepme'],W,'mdrun',env))
    rec['source_unchanged']=all(sha(Path(p))==h for p,h in source_hash.items())
    rec['native_logs']=[str(p) for p in W.glob('relocation*.log')]
    records.append(rec)
    (R/'runtime_verification.json').write_text(json.dumps({'policy':policy,'cases':records,'production_gate_open':False},indent=2)+'\n')
free=shutil.disk_usage(B).free
sizes=[(Q/ph/'npt.xtc').stat().st_size for ph in ['pH6.0','pH7.4']]
bytes_per_frame=sum(sizes)/(2*5001)
production_frames=4000*1000/0.2
capacity={'free_bytes':free,'observed_xtc_bytes':sizes,'frames_per_observed_file':5001,'observed_mean_bytes_per_frame':bytes_per_frame,'required_production_ns':4000,'recording_interval_ps':0.2,'estimated_production_frames':production_frames,'estimated_production_xtc_bytes_same_recording':production_frames*bytes_per_frame,'estimate_excludes':'20 ns enhanced equilibration, protonation/energy/bias records, analysis copies and failed attempts','storage_blocker_scope':'Existing all-atom native recording configuration cannot be retained locally for the full required budget. Estimate, not a strict compression lower bound. No cadence or atom-selection reduction authorized or performed. No artifacts deleted.'}
(R/'storage_capacity.json').write_text(json.dumps(capacity,indent=2)+'\n')
print(json.dumps({'cases':records,'storage':capacity,'all_accepted_preparation_hashes_match':True,'accepted_artifact_count':len(integrity)},indent=2))
