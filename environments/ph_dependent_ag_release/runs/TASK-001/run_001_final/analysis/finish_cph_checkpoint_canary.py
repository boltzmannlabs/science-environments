"""Complete only the NPT half of the checkpoint canary after an MDP alias fix."""
from pathlib import Path
import subprocess,os,re,json,time
import numpy as np
R=Path(__file__).resolve().parents[1];S=R/'software_validation/cph_stability_pilot';D=R/'software_validation/cph_restart_canary';G=R/'tooling/gromacs_cph_install/bin/gmx'
E=os.environ.copy();E['OMP_NUM_THREADS']='8';E['MKL_NUM_THREADS']='1'
text=(S/'pilot6.mdp').read_text()
for k,v in {'nsteps':int(round(10.4/.002)),'pcoupl':'C-rescale','pcoupltype':'isotropic','ref-p':1.0,'tau-p':5.0,'compressibility':4.5e-5,'refcoord-scaling':'com','continuation':'yes','gen-vel':'no'}.items():
    key=''.join('[-_]' if c in '-_' else re.escape(c) for c in k);pat=r'(?m)^\s*'+key+r'\s*=.*$';line=k+' = '+str(v);text=re.sub(pat,line,text) if re.search(pat,text) else text+'\n'+line+'\n'
(D/'canary_npt_fixed.mdp').write_text(text)
records=json.loads((D/'execution.json').read_text())
for name,args in [('07_fixed_npt_grompp',['grompp','-f','canary_npt_fixed.mdp','-c','pilot6.gro','-t','pilot6.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','canary_npt.tpr']),('08_npt_checkpoint_restart',['mdrun','-s','canary_npt.tpr','-deffnm','pilot6','-cpi','pilot6.cpt','-append','-cpt','.1','-ntmpi','1','-ntomp','8','-pin','off']),('09_lambda_npt',['cphmd','-s','canary_npt.tpr','-e','pilot6.edr','-o','canary_lambda_npt','-numplot','1'])]:
    t=time.monotonic();p=subprocess.run([str(G),*args],cwd=D,env=E,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=120);(D/(name+'.stdout.log')).write_text(p.stdout);records.append({'name':name,'args':args,'returncode':p.returncode,'elapsed_seconds':time.monotonic()-t});(D/'execution.json').write_text(json.dumps(records,indent=2)+'\n');print(name,p.returncode,flush=True)
    if p.returncode:print(p.stdout[-10000:],flush=True);raise SystemExit(p.returncode)
def read(p):return np.array([[float(x) for x in l.split()] for l in p.read_text().splitlines() if l.strip() and not l.startswith(('#','@'))])
for i in range(1,83):
    original=read(S/('pilot6_lambda-coord-'+str(i)+'.xvg'));nvt=read(D/('canary_lambda_nvt-coord-'+str(i)+'.xvg'));npt=read(D/('canary_lambda_npt-coord-'+str(i)+'.xvg'))
    assert np.array_equal(original,nvt[:len(original)]) and np.array_equal(nvt,npt[:len(nvt)])
    assert abs(nvt[-1,0]-10.2)<1e-4 and abs(npt[-1,0]-10.4)<1e-4
result={'checkpoint_append_continuation_verified':True,'NVT_to_NPT_checkpoint_transition_verified':True,'lambda_histories_preserved':82,'original_pilot_not_modified':True,'extra_NVT_ps':.2,'extra_NPT_ps':.2,'configuration_fix':'ref_p/ref-p and tau_p/tau-p are aliases; replaced existing keys instead of adding duplicates. Failed config and logs preserved.','purpose':'Restart canary only; not mandatory equilibration','GaMD':False}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
