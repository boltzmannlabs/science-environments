"""Verify real CpH checkpoint continuation and NVT-to-NPT transition on copies."""
from pathlib import Path
import os,subprocess,shutil,re,json,time
import numpy as np
R=Path(__file__).resolve().parents[1];S=R/'software_validation/cph_stability_pilot';D=R/'software_validation/cph_restart_canary';D.mkdir(exist_ok=True)
G=R/'tooling/gromacs_cph_install/bin/gmx';E=os.environ.copy();E['OMP_NUM_THREADS']='8';E['MKL_NUM_THREADS']='1'
assert not (D/'execution.json').exists(),'Do not silently repeat a canary'
for name in ['pilot6.log','pilot6.edr','pilot6.xtc','pilot6.cpt','pilot6.gro','pilot6.mdp','topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','phneutral.pdb','index.ndx']:shutil.copy2(S/name,D/name)
shutil.copytree(S/'charmm36-mar2019-cphmd.ff',D/'charmm36-mar2019-cphmd.ff',dirs_exist_ok=True)
steps=[]
def run(name,args):
    t=time.monotonic();p=subprocess.run([str(G),*args],cwd=D,env=E,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=180);(D/(name+'.stdout.log')).write_text(p.stdout);steps.append({'name':name,'args':args,'returncode':p.returncode,'elapsed_seconds':time.monotonic()-t});(D/'execution.json').write_text(json.dumps(steps,indent=2)+'\n');print(name,p.returncode,flush=True)
    if p.returncode:print(p.stdout[-9000:],flush=True);raise SystemExit(p.returncode)
threads=['-ntmpi','1','-ntomp','8','-pin','off']
run('01_extend',['convert-tpr','-s',str(S/'pilot6.tpr'),'-extend','.2','-o','canary_nvt.tpr'])
run('02_nvt_restart',['mdrun','-s','canary_nvt.tpr','-deffnm','pilot6','-cpi','pilot6.cpt','-append','-cpt','.1',*threads])
run('03_lambda_nvt',['cphmd','-s','canary_nvt.tpr','-e','pilot6.edr','-o','canary_lambda_nvt','-numplot','1'])
text=(S/'pilot6.mdp').read_text()
settings={'nsteps':int(round(10.4/.002)),'pcoupl':'C-rescale','pcoupltype':'isotropic','ref-p':1.0,'tau-p':5.0,'compressibility':4.5e-5,'refcoord-scaling':'com','continuation':'yes','gen-vel':'no'}
for k,v in settings.items():
    pattern=r'(?m)^\s*'+re.escape(k)+r'\s*=.*$';new=k+' = '+str(v)
    text=re.sub(pattern,new,text) if re.search(pattern,text) else text+'\n'+new+'\n'
(D/'canary_npt.mdp').write_text(text)
run('04_npt_grompp',['grompp','-f','canary_npt.mdp','-c','pilot6.gro','-t','pilot6.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','canary_npt.tpr'])
run('05_npt_restart',['mdrun','-s','canary_npt.tpr','-deffnm','pilot6','-cpi','pilot6.cpt','-append','-cpt','.1',*threads])
run('06_lambda_npt',['cphmd','-s','canary_npt.tpr','-e','pilot6.edr','-o','canary_lambda_npt','-numplot','1'])
def read(p):return np.array([[float(x) for x in l.split()] for l in p.read_text().splitlines() if l.strip() and not l.startswith(('#','@'))])
for i in range(1,83):
    orig=read(S/('pilot6_lambda-coord-'+str(i)+'.xvg'));nvt=read(D/('canary_lambda_nvt-coord-'+str(i)+'.xvg'));npt=read(D/('canary_lambda_npt-coord-'+str(i)+'.xvg'))
    assert np.array_equal(orig,nvt[:len(orig)]) and np.array_equal(nvt,npt[:len(nvt)])
    assert abs(nvt[-1,0]-10.2)<1e-4 and abs(npt[-1,0]-10.4)<1e-4
result={'checkpoint_append_continuation_verified':True,'NVT_to_NPT_checkpoint_transition_verified':True,'lambda_histories_preserved':82,'original_pilot_not_modified':True,'extra_NVT_ps':.2,'extra_NPT_ps':.2,'GaMD':False,'purpose':'Restart canary only; not mandatory equilibration'}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
