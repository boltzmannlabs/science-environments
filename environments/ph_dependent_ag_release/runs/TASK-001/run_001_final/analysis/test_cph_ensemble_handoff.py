"""Test an explicit ensemble handoff; native checkpoints cannot change barostats.
Physical coordinates/velocities come from -t; CpH coordinates are round-trip float32
from the native EDR. CpH momenta use native seeded initialization, not continuation.
"""
from pathlib import Path
import subprocess,os,re,json,time
import numpy as np
R=Path(__file__).resolve().parents[1];S=R/'software_validation/cph_stability_pilot';D=R/'software_validation/cph_restart_canary';G=R/'tooling/gromacs_cph_install/bin/gmx';E=os.environ.copy();E['OMP_NUM_THREADS']='8'
p=subprocess.run([str(R/'tooling/cph_edr_last'),str(D/'pilot6.edr')],capture_output=True,text=True,check=True);state=json.loads(p.stdout);assert abs(state['time_ps']-10.4)<1e-5 and len(state['coordinates'])==82
(D/'native_nvt_final_lambda_state.json').write_text(json.dumps(state,indent=2)+'\n')
text=(S/'pilot6.mdp').read_text();n=0;settings={'nsteps':int(round(.2/.002)),'init-step':int(round(state['time_ps']/.002)),'tinit':0,'pcoupl':'C-rescale','pcoupltype':'isotropic','ref-p':1.0,'tau-p':5.0,'compressibility':4.5e-5,'refcoord-scaling':'com','continuation':'yes','gen-vel':'no'}
for line in text.splitlines():
    m=re.match(r'(lambda-dynamics-atom-set\d+-initial-lambda)\s*=\s*([^;]+)',line.strip())
    if m:
        size=len(m.group(2).split());settings[m.group(1)]=' '.join(format(v,'.9g') for v in state['coordinates'][n:n+size]);n+=size
assert n==82
for k,v in settings.items():
    key=''.join('[-_]' if c in '-_' else re.escape(c) for c in k);pat=r'(?m)^\s*'+key+r'\s*=.*$';line=k+' = '+str(v);text=re.sub(pat,line,text) if re.search(pat,text) else text+'\n'+line+'\n'
(D/'canary_npt_handoff.mdp').write_text(text)
for name,args in [('10_handoff_grompp',['grompp','-f','canary_npt_handoff.mdp','-c','pilot6.gro','-t','pilot6.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','canary_npt_handoff.tpr']),('11_handoff_npt',['mdrun','-s','canary_npt_handoff.tpr','-deffnm','canary_npt_handoff','-cpt','.1','-ntmpi','1','-ntomp','8','-pin','off']),('12_handoff_lambda',['cphmd','-s','canary_npt_handoff.tpr','-e','canary_npt_handoff.edr','-o','handoff_lambda','-numplot','1'])]:
    p=subprocess.run([str(G),*args],cwd=D,env=E,text=True,capture_output=True,timeout=120);(D/(name+'.stdout.log')).write_text(p.stdout+p.stderr);print(name,p.returncode,flush=True)
    if p.returncode:print(p.stdout[-2000:]+p.stderr[-9000:],flush=True);raise SystemExit(p.returncode)
p=subprocess.run([str(R/'tooling/cph_edr_last'),str(D/'canary_npt_handoff.edr')],capture_output=True,text=True,check=True);last=json.loads(p.stdout);assert abs(last['time_ps']-10.6)<1e-5
original=np.array(state['coordinates'],dtype=np.float32);written=np.array([float(x) for k,v in settings.items() if '-initial-lambda' in k for x in str(v).split()],dtype=np.float32);assert np.array_equal(original,written)
result={'same_ensemble_checkpoint_restart_tested':True,'NVT_to_NPT_explicit_handoff_tested':True,'CpH_coordinates_float32_round_trip_exact':True,'lambda_coordinates_transferred':len(original),'lambda_velocities':'Native seeded reinitialization at ensemble boundary; NOT checkpoint continuation','physical_state':'Native grompp -t reads checkpoint coordinates and velocities','canary_NPT_duration_ps':.2,'canary_final_time_ps':last['time_ps'],'GaMD':False,'production':False,'native_checkpoint_limitation':'Different state flags prohibit changing barostat with -cpi; original failed attempt preserved.'}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
