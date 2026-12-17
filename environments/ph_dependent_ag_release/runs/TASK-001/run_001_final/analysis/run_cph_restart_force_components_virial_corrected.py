"""Compare pH 6 seam cumulative component forces on an isolated diagnostic engine."""
from pathlib import Path
import csv,hashlib,json,os,shutil,subprocess,sys
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_restart_force_components_virial_corrected';assert not D.exists();D.mkdir();S=R/'software_validation/cph_gamd_live_probe/pH6.0';G=R/'tooling/gromacs_cph_component_diagnostic_install/bin/gmx';LIB=R/'tooling/experimental_cph_gamd_component_diagnostic/libcph_gamd_component.so'
names=['npt'+s for s in ['.log','.edr','.xtc','.cpt','.gro']]+['live.tpr','cph-gamd-fixed-test.in']
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
hashes={n:sha(S/n) for n in names}
for b in ['uninterrupted','split']:
 W=D/b;W.mkdir()
 for n in names:shutil.copy2(S/n,W/n)
 shutil.copy2(R/'software_validation/cph_gamd_restart_deterministic/pH6.0/uninterrupted/full.tpr',W/'full.tpr')
assert sha(D/'uninterrupted/full.tpr')==sha(D/'split/full.tpr')
env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',LD_PRELOAD=str(LIB),SCI_CPH_GAMD_FIXED_TEST='1',LD_LIBRARY_PATH=str(R/'tooling/gromacs_cph_component_diagnostic_install/lib')+os.pathsep+os.environ.get('LD_LIBRARY_PATH',''))
def run(branch,label,extra=()):
 W=D/branch;E=env.copy();E['SCI_RESTART_TRACE_LABEL']=label
 args=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(W/(label+'.stdout.log')),'--seconds','900','--',str(G),'mdrun','-s','full.tpr','-deffnm','npt','-cpi','npt.cpt','-append','-cpt','.1','-ntmpi','1','-ntomp','1','-pin','off','-reprod','-notunepme',*extra]
 with (W/(label+'.supervisor.log')).open('w') as f:p=subprocess.run(args,cwd=W,env=E,stdout=f,stderr=subprocess.STDOUT)
 assert p.returncode==0,(label,p.returncode);shutil.copy2(W/'cph-gamd-fixed-evaluations.csv',W/(label+'.bias.csv'))
run('uninterrupted','full');run('split','segment',['-nsteps','200']);run('split','resume')
def arr(branch,label,component):
 a=np.loadtxt(D/branch/('component-'+label+'-'+component+'.txt'));assert a.shape==(84956,4) and np.array_equal(a[:,0],np.arange(84956));return a[:,1:]
components=['after_short_range_nonbonded','after_listed_and_bias','after_long_range','bias_correction','virial_buffer_before_long_range','virial_buffer_after_long_range'];F={x:arr('uninterrupted','full',x) for x in components};M={x:arr('split','segment',x) for x in components};T={x:arr('split','resume',x) for x in components}
def stats(a):
 norms=np.linalg.norm(a,axis=1);return {'max_component_abs':float(np.abs(a).max()),'atom_vector_RMS':float(np.sqrt(np.mean(norms*norms))),'max_vector':float(norms.max()),'max_vector_atom_index_zero_based':int(np.argmax(norms))}
Deltas={k:T[k]-F[k] for k in components};delta_short=Deltas[components[0]];delta_listed=Deltas[components[1]]-Deltas[components[0]];delta_long=Deltas['virial_buffer_after_long_range']-Deltas['virial_buffer_before_long_range'];delta_bias=Deltas['bias_correction']
out={'pH':6.0,'scope':'Native single-precision cumulative force-buffer increments at the seam; separate cumulative shift-force and virial-force buffers; real-space and long-range groups combine electrostatic and van der Waals contributions','units':'kJ/mol/nm','pre_restart_component_exact':{k:bool(np.array_equal(F[k],M[k])) for k in components},'differences_resumed_minus_uninterrupted':{'short_range_nonbonded':stats(delta_short),'listed_including_bias_and_restraints':stats(delta_listed),'long_range_virial_buffer_increment':stats(delta_long),'explicit_bias_correction':stats(delta_bias),'listed_less_explicit_bias_approx':stats(delta_listed-delta_bias),'shift_force_buffer_snapshot':stats(Deltas[components[2]])},'rounding_note':'Increments reconstructed from cumulative float32 force arrays; subtraction of accumulated sums is approximate. The separate virial buffer contains direct-virial forces including long-range and position restraints; individual electrostatic and LJ contributions remain combined.','source_inputs_unchanged':all(sha(S/n)==h for n,h in hashes.items()),'production_gate_open':False}
(D/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
