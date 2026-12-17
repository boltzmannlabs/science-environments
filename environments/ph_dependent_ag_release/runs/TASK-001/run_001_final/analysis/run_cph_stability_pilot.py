"""Bounded minimization, thermalization and conventional CpH stability pilot."""
from pathlib import Path
import subprocess,os,json,re,shutil,time,argparse
R=Path(__file__).resolve().parents[1];S=R/'software_validation/cph_w1_smoke';D=R/'software_validation/cph_stability_pilot';D.mkdir(exist_ok=True)
G=R/'tooling/gromacs_cph_install/bin/gmx';a=argparse.ArgumentParser();a.add_argument('--stage',choices=['minimize','pH6'],required=True);stage=a.parse_args().stage
E=os.environ.copy();E.update({'OMP_NUM_THREADS':'8','OPENBLAS_NUM_THREADS':'4','MKL_NUM_THREADS':'1'})
for name in ['topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','index.ndx','phneutral.pdb','phrecord.dat','lambdareference.dat','residuetypes.dat']:
    if not (D/name).exists():shutil.copy2(S/name,D/name)
if not (D/'charmm36-mar2019-cphmd.ff').exists():shutil.copytree(S/'charmm36-mar2019-cphmd.ff',D/'charmm36-mar2019-cphmd.ff')
policy={'scope':'Bounded preparation/stability diagnostics, not mandatory equilibration or production, not GaMD','pH_first':6.0,'pH_second':7.4,'second_pH_gate':'Only after first active-CpH pilot completes and diagnostics are reviewed','temperature_target_K':310,'timestep_ps':0.002,'force_field':'Existing phbuilder modified CHARMM36m/TIP3P','ions_and_box':'Unchanged from preceding W1 smoke system','restraints':'Existing pdb2gmx heavy-atom POSRES with original phneutral.pdb reference','minimization_force_criterion_kJ_mol_nm':1000,'minimization_max_attempts':2,'minimization_iteration_cap_per_attempt':5000,'minimization_steps_nm':[0.002,0.0005],'fixed_charge_NVT_warmup_steps':10000,'fixed_charge_NVT_warmup_ps':20,'active_CpH_pilot_steps':5000,'active_CpH_pilot_ps':10,'coordinate_recording_ps':0.2,'lambda_recording_ps':0.02,'lambda_seeds':[1758410685,-17566410],'molecular_velocity_seed':638291,'CPU_threads':8,'screening_gates':{'minimization':'Native termination reports Fmax < 1000, not merely return code zero','temperature':'Mean over last half of NVT warm-up and pilot within 5% of 310 K; diagnostic threshold only','lambda':'Finite recorded values within native (-0.15,1.15) safety bounds and no native assertion','charge':'Reconstruct using native interpolation and compare with output-rounding bound, not an invented exact-zero claim','stability':'No fatal error or LINCS warning; all energy/temperature values finite'},'production_ns':0}
if not (D/'pilot_policy.json').exists():(D/'pilot_policy.json').write_text(json.dumps(policy,indent=2)+'\n')
steps=json.loads((D/'execution.json').read_text()) if (D/'execution.json').exists() else []
def mdp(src,out,settings):
    text=(S/src).read_text()
    for key,value in settings.items():
        pat=r'(?m)^\s*'+re.escape(key)+r'\s*=.*$';new=key+' = '+str(value)
        text=re.sub(pat,new,text) if re.search(pat,text) else text+'\n'+new+'\n'
    assert not (D/out).exists(),'Preserve existing configuration; do not silently overwrite an attempt'
    (D/out).write_text('; PREPARATION / STABILITY PILOT ONLY, NOT PRODUCTION\n'+text)
def run(name,args,stdin=None,timeout=1000):
    assert not (D/(name+'.stdout.log')).exists(),'Do not repeat a recorded phase silently'
    start=time.monotonic();p=subprocess.run([str(G),*args],cwd=D,env=E,text=True,input=stdin,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout)
    (D/(name+'.stdout.log')).write_text(p.stdout);steps.append({'name':name,'command':[str(G),*args],'returncode':p.returncode,'elapsed_seconds':time.monotonic()-start,'stdin':stdin});(D/'execution.json').write_text(json.dumps(steps,indent=2)+'\n');print(name,p.returncode,flush=True)
    if p.returncode:
        print(p.stdout[-10000:],flush=True);raise SystemExit(p.returncode)
    return p.stdout
threads=['-ntmpi','1','-ntomp','8','-pin','off']
if stage=='minimize':
    start=S/'smoke_EM.gro';result=None
    for attempt,step in enumerate(policy['minimization_steps_nm'],1):
        stem='min'+str(attempt);mdp('smoke_EM.mdp',stem+'.mdp',{'nsteps':5000,'emstep':step,'emtol':1000})
        run(stem+'_grompp',['grompp','-f',stem+'.mdp','-c',str(start),'-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o',stem+'.tpr','-pp',stem+'_processed.top','-maxwarn','1'])
        run(stem+'_mdrun',['mdrun','-deffnm',stem,*threads])
        text=(D/(stem+'.log')).read_text();match=re.search(r'Maximum force\s*=\s*([+\-\d.eE]+)',text);assert match
        fmax=float(match.group(1));converged='converged to Fmax' in text and fmax<1000
        result={'attempt':attempt,'native_log':str(D/(stem+'.log')),'final_coordinate':str(D/(stem+'.gro')),'Fmax_kJ_mol_nm':fmax,'converged':converged,'criterion':1000,'reviewed_warning':'Steepest-descent freezes lambda coordinates intentionally; exactly one EM warning permitted'}
        (D/'minimization_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
        if converged:break
        start=D/(stem+'.gro')
    assert result['converged'],'Bounded minimization did not reach criterion; no dynamics launched'
else:
    m=json.loads((D/'minimization_result.json').read_text());assert m['converged']
    common={'lambda-dynamics-random-seed':1758410685,'lambda-dynamics-random-vv-seed':-17566410,'ref-t':310,'pcoupl':'no','nstxout-compressed':100,'nstenergy':10,'nstlog':100,'nstcalcenergy':10,'lambda-dynamics-update-nst':10,'define':'-DPOSRES','constraints':'h-bonds'}
    mdp('smoke_MD.mdp','warmup6.mdp',{**common,'nsteps':10000,'lambda-dynamics-calibration':'yes','gen-vel':'yes','gen-temp':310,'gen-seed':638291,'continuation':'no'})
    run('warmup6_grompp',['grompp','-f','warmup6.mdp','-c',m['final_coordinate'],'-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','warmup6.tpr'])
    run('warmup6_mdrun',['mdrun','-deffnm','warmup6',*threads])
    run('warmup6_energy',['energy','-f','warmup6.edr','-o','warmup6_energy.xvg'],stdin='Temperature\nPotential\nTotal-Energy\nPressure\n0\n')
    import numpy as np
    energy_lines=(D/'warmup6_energy.xvg').read_text().splitlines()
    legend=next(re.search(r'@\s+s(\d+)\s+legend\s+"Temperature"',line) for line in energy_lines if re.search(r'@\s+s(\d+)\s+legend\s+"Temperature"',line))
    values=np.array([[float(v) for v in line.split()] for line in energy_lines if line.strip() and not line.startswith(('#','@'))]);assert np.isfinite(values).all()
    tail=values[values[:,0]>=values[-1,0]/2,int(legend.group(1))+1]
    mean=float(tail.mean());temp_gate={'last_half_mean_temperature_K':mean,'target_K':310,'relative_tolerance':0.05,'passed':bool(abs(mean-310)<=0.05*310)}
    (D/'warmup_temperature_gate.json').write_text(json.dumps(temp_gate,indent=2)+'\n');print(json.dumps(temp_gate),flush=True)
    assert temp_gate['passed'],'Warm-up temperature screen failed; active CpH pilot not launched'
    assert 'LINCS WARNING' not in (D/'warmup6.log').read_text().upper()
    mdp('smoke_MD.mdp','pilot6.mdp',{**common,'nsteps':5000,'lambda-dynamics-calibration':'no','gen-vel':'no','continuation':'yes'})
    run('pilot6_grompp',['grompp','-f','pilot6.mdp','-c','warmup6.gro','-t','warmup6.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','pilot6.tpr'])
    run('pilot6_mdrun',['mdrun','-deffnm','pilot6',*threads])
    run('pilot6_lambda',['cphmd','-s','pilot6.tpr','-e','pilot6.edr','-o','pilot6_lambda','-numplot','1'])
    run('pilot6_energy',['energy','-f','pilot6.edr','-o','pilot6_energy.xvg'],stdin='Temperature\nPotential\nTotal-Energy\nPressure\n0\n')
    run('pilot6_check',['check','-f','pilot6.xtc'])
print('STAGE_COMMANDS_FINISHED_NATIVE_OUTPUT_REVIEW_REQUIRED',stage,flush=True)
