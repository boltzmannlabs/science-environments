"""One bounded warm-up recovery for the failed CpHMD smoke test."""
from pathlib import Path
import subprocess,os,re,json,time
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_w1_smoke';G=R/'tooling/gromacs_cph_install/bin/gmx'
E=os.environ.copy();E.update({'OMP_NUM_THREADS':'4','OPENBLAS_NUM_THREADS':'4','MKL_NUM_THREADS':'1'})
base=(D/'smoke_MD.mdp').read_text()
def make(name,settings):
    text=base
    for key,val in settings.items():
        pat=r'(?m)^\s*'+re.escape(key)+r'\s*=.*$';replacement=key+' = '+str(val)
        text=re.sub(pat,replacement,text) if re.search(pat,text) else text+'\n'+replacement+'\n'
    (D/name).write_text('; BOUNDED SOFTWARE DIAGNOSTIC ONLY\n'+text)
common={'lambda-dynamics-random-seed':1758410685,'lambda-dynamics-random-vv-seed':-17566410}
make('recovery_warmup.mdp',{**common,'nsteps':1000,'lambda-dynamics-calibration':'yes','gen-vel':'yes','continuation':'no','nstxout-compressed':100})
make('recovery_cph.mdp',{**common,'nsteps':100,'lambda-dynamics-calibration':'no','gen-vel':'no','continuation':'yes'})
policy={'reason':'Unwarmed CpH smoke test triggered lambda-range safety assertion; preserve the failed trajectory and do not disable bounds checks','maximum_recovery_attempts':1,'warmup_steps':1000,'warmup_time_ps':2.0,'warmup_protonation':'Fixed initial charges, calibration mode; not CpH sampling','active_CpH_steps':100,'active_CpH_time_ps':0.2,'temperature_target_K':310,'timestep_ps':0.002,'lambda_velocity_seed':1758410685,'lambda_thermostat_seed':-17566410,'seed_provenance':'Exact seeds reported by original failed grompp, reused rather than seed-screened','GaMD':False,'production':False,'minimization_limitation':'Prior 1000-step minimization reached its iteration cap, Fmax 1843.3165 kJ/mol/nm; no convergence claim'}
(D/'recovery_policy.json').write_text(json.dumps(policy,indent=2)+'\n')
records=[]
def run(name,args):
    t=time.monotonic();p=subprocess.run([str(G),*args],cwd=D,env=E,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=360)
    (D/(name+'.stdout.log')).write_text(p.stdout);records.append({'name':name,'command':[str(G),*args],'returncode':p.returncode,'elapsed_seconds':time.monotonic()-t});(D/'recovery_execution.json').write_text(json.dumps(records,indent=2)+'\n');print(name,p.returncode,flush=True)
    if p.returncode:print(p.stdout[-10000:],flush=True);raise SystemExit(p.returncode)
run('13_warmup_grompp',['grompp','-f','recovery_warmup.mdp','-c','smoke_EM.gro','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','recovery_warmup.tpr'])
run('14_warmup_mdrun',['mdrun','-deffnm','recovery_warmup','-ntmpi','1','-ntomp','4','-pin','off'])
run('15_recovery_CpH_grompp',['grompp','-f','recovery_cph.mdp','-c','recovery_warmup.gro','-t','recovery_warmup.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','recovery_cph.tpr'])
run('16_recovery_CpH_mdrun',['mdrun','-deffnm','recovery_cph','-ntmpi','1','-ntomp','4','-pin','off'])
run('17_recovery_lambda',['cphmd','-s','recovery_cph.tpr','-e','recovery_cph.edr','-o','recovery_lambda','-numplot','1'])
run('18_recovery_trajectory',['check','-f','recovery_cph.xtc'])
print('RECOVERY_COMMANDS_EXECUTED_REQUIRES_OUTPUT_VERIFICATION',flush=True)
