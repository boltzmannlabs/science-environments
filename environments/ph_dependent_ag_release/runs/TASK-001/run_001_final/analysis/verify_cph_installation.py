"""Verify actual installed binaries, completed CpH smoke outputs, and resource history."""
from pathlib import Path
import subprocess,os,json,re,hashlib,datetime
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_w1_smoke';G=R/'tooling/gromacs_cph_install/bin/gmx';P=R/'tooling/cph_env/bin/phbuilder'
E=os.environ.copy();E['OMP_NUM_THREADS']='4';E['MKL_NUM_THREADS']='1'
def command(args):
    p=subprocess.run([str(x) for x in args],capture_output=True,text=True,env=E,timeout=30);assert p.returncode==0,(args,p.stderr);return p.stdout+p.stderr
version=command([G,'--version']);helptext=command([G,'cphmd','-h']);phhelp=command([P,'-h'])
assert 'GPU support:        disabled' in version and 'VERSION 1.3' in phhelp and 'lambda' in helptext.lower()
commits={n:command(['git','-C',R/'tooling'/n,'rev-parse','HEAD']).strip() for n in ['gromacs_cph_source','phbuilder_source']}
arrays=[];per_coordinate=[]
for path in sorted(D.glob('recovery_lambda-coord-*.xvg'),key=lambda p:int(re.search(r'coord-(\d+)',p.name).group(1))):
    data=np.asarray([[float(x) for x in line.split()] for line in path.read_text().splitlines() if line.strip() and not line.startswith(('#','@'))])
    assert data.ndim==2 and data.shape[1]==2 and np.isfinite(data).all()
    assert abs(float(data[0,0]))<1e-6 and abs(float(data[-1,0])-.2)<1e-5
    arrays.append(data);per_coordinate.append({'file':path.name,'frames':len(data),'initial':float(data[0,1]),'final':float(data[-1,1]),'minimum':float(data[:,1].min()),'maximum':float(data[:,1].max()),'changed':bool(np.ptp(data[:,1])>1e-6)})
assert len(arrays)==82 and all(np.array_equal(a[:,0],arrays[0][:,0]) for a in arrays)
values=np.array([a[:,1] for a in arrays]).T;assert values.min()>-.15 and values.max()<1.15
np.savetxt(D/'lambda_timeseries.csv',np.column_stack([arrays[0][:,0],values]),delimiter=',',header=','.join(['time_ps']+['lambda_'+str(i+1) for i in range(len(arrays))]),comments='')
traj=(D/'18_recovery_trajectory.stdout.log').read_text();assert re.search(r'# Atoms\s+84956',traj) and re.search(r'Coords\s+2\s+0\.2',traj)
md=(D/'recovery_cph.log').read_text();assert 'Finished mdrun' in md and re.search(r'\s+100\s+0\.20000',md)
assert re.search(r'lambda_dynamics\s*= true',md)
audit=json.loads((D/'topology_identity_audit.json').read_text());assert audit['fixed_sequences_verified'] and len(audit['disulfides'])==4
recovery=json.loads((D/'recovery_execution.json').read_text());assert len(recovery)==6 and all(x['returncode']==0 for x in recovery)
resource=[];pause_events=[]
for name in ['gromacs_cph_build.log','cph_W1_smoke_execution.log','cph_W1_smoke_execution_attempt2.log','cph_W1_smoke_recovery.log']:
    path=R/'logs'/(name+'.resources.jsonl');resource.extend(json.loads(line) for line in path.read_text().splitlines())
    pause_events.extend(json.loads((R/'logs'/(name+'.execution.json')).read_text())['events'])
result={'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'installation':'INSTALLED_AND_CLI_VERIFIED','GROMACS_version':'2021-beta1-dev-UNCHECKED constant-pH fork','phbuilder_version':'1.3','source_commits':commits,'GPU_support':False,'OpenMP_threads':4,'gmx_executable':str(G),'phbuilder_executable':str(P),'activation_script':str(R/'tooling/activate_cph.sh'),'test_result':'BOUNDED_CPH_RUNTIME_CHECK_COMPLETED','system':'Supplied W1 antigen-free paired-chain Fab','atoms_with_solvent_and_ions':84956,'protein_residues':430,'fixed_substitutions_verified':True,'disulfides_verified':4,'pH':6.0,'temperature_target_K':310,'timestep_fs':2.0,'active_CpH_steps':100,'active_CpH_duration_ps':float(arrays[0][-1,0]),'fixed_protonation_warmup_ps':2.0,'coordinate_frames':2,'lambda_coordinates':len(arrays),'lambda_samples_per_coordinate':len(arrays[0]),'lambda_coordinates_changed':int(sum(x['changed'] for x in per_coordinate)),'minimum_recorded_lambda':float(values.min()),'maximum_recorded_lambda':float(values.max()),'all_outputs_finite':True,'resources':{'minimum_available_RAM_GiB':min(x['RAM_available_GiB'] for x in resource),'maximum_CPU_used_percent':max(x['CPU_used_percent'] for x in resource),'pause_resume_events':pause_events},'GaMD':False,'production_ns_executed':0,'pH_specific_PMF_calculated':False,'scientific_limitations':['Prerelease fork; this short runtime check does not establish scientific validation or production stability.','Initial unwarmed active-CpH attempt failed its lambda-range assertion after recorded data through 0.18 ps. Failed outputs and logs retained.','The successful retry followed 2 ps fixed-protonation solvent warm-up, reusing the original reported lambda seeds instead of seed-screening.','1000-step static minimization reached its iteration cap; Fmax 1843.3165 kJ/mol/nm, not convergence.','310 K is the thermostat target; 2 ps warm-up does not establish an equilibrated temperature or ensemble.','No GPU build, full unit/regression suite, pH 7.4 trajectory, GaMD coupling or reweighting validation was performed.','Conventional constant-pH runtime capability does not complete the original mandated coupled-GaMD protocol.'],'installation_adaptations':['CPU-only six-worker GCC13 build using existing FFTW libraries.','CLI-focused installation: optional GMXAPI and NBLIB API installation disabled after their unbuilt install artifacts blocked installation. No scientific engine source was modified.','Exactly one reviewed EM-only grompp warning was permitted: lambda coordinates remain fixed under steepest-descent minimization. No MD grompp warning was bypassed.'],'per_coordinate':per_coordinate}
paths=[G,P,R/'tooling/activate_cph.sh',D/'recovery_cph.tpr',D/'recovery_cph.xtc',D/'recovery_cph.edr',D/'recovery_cph.cpt',D/'recovery_cph.log',D/'smoke_MD.log',D/'recovery_policy.json',D/'topology_identity_audit.json',D/'lambda_timeseries.csv',D/'test_policy.json',R/'analysis/verify_cph_installation.py']
result['artifact_sha256']={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['per_coordinate','artifact_sha256','scientific_limitations','installation_adaptations']},indent=2))
