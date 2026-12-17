"""Matched pH 7.4 conventional-CpH diagnostic, gated on reviewed pH 6.0 pilot."""
from pathlib import Path
import os,subprocess,re,json,shutil,time
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_stability_pilot';W=D/'pH7_4';W.mkdir(exist_ok=True)
G=R/'tooling/gromacs_cph_install/bin/gmx';P=R/'tooling/cph_env/bin/phbuilder'
gate=json.loads((D/'pilot6_diagnostics.json').read_text());assert gate['all_declared_short_pilot_screens_met']
E=os.environ.copy();E.update({'PATH':str(G.parent)+os.pathsep+E.get('PATH',''),'GMXPH_BASEPATH':str(R/'tooling/gromacs_cph_install'),'OMP_NUM_THREADS':'8','OPENBLAS_NUM_THREADS':'4','MKL_NUM_THREADS':'1'})
for name in ['topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','index.ndx','phneutral.pdb','phrecord.dat','lambdareference.dat','residuetypes.dat']:
    if not (W/name).exists():shutil.copy2(D/name,W/name)
if not (W/'charmm36-mar2019-cphmd.ff').exists():shutil.copytree(D/'charmm36-mar2019-cphmd.ff',W/'charmm36-mar2019-cphmd.ff')
policy={'pH':7.4,'purpose':'Matched short conventional-CpH pilot, not production','pH6_gate':str(D/'pilot6_diagnostics.json'),'requested_steps':5000,'requested_time_ps':10,'temperature_K':310,'timestep_ps':.002,'physical_topology':'Byte-identical topologies, atom ordering, box, ions, buffers, restraints and starting coordinates','shared_fixed_protonation_warmup':str(D/'warmup6.cpt'),'warmup_reuse_reason':'Warm-up used fixed initial charges/calibration mode; protonation was not sampled and no pH-dependent protonation force was applied to molecular coordinates. Both pilots start from this same common state.','initial_protonation':'Same recorded initial states for controlled pilot comparison; not equilibrated populations','seeds':'Same recorded lambda seeds as pH6 for paired setup checks, not independent replicas','allowed_pH_parameter_differences':['lambda-dynamics-simulation-ph','lambda-dynamics-group-type3-state-1-reference-pka'],'GaMD':False,'production_ns':0}
(W/'matched_pilot_policy.json').write_text(json.dumps(policy,indent=2)+'\n')
records=[]
def run(name,args,stdin=None,timeout=1000):
    assert not (W/(name+'.stdout.log')).exists()
    t=time.monotonic();p=subprocess.run([str(x) for x in args],cwd=W,env=E,text=True,input=stdin,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout)
    (W/(name+'.stdout.log')).write_text(p.stdout);records.append({'name':name,'command':[str(x) for x in args],'returncode':p.returncode,'elapsed_seconds':time.monotonic()-t});(W/'execution.json').write_text(json.dumps(records,indent=2)+'\n');print(name,p.returncode,flush=True)
    if p.returncode:print(p.stdout[-10000:],flush=True);raise SystemExit(p.returncode)
def parse(path):
    values={}
    for line in path.read_text().splitlines():
        line=line.split(';')[0]
        if '=' in line:k,v=line.split('=',1);values[k.strip()]=v.strip()
    return values
run('genparams7',[P,'genparams','-f','phneutral.pdb','-ph','7.4','-nstout','100'])
old=parse(R/'software_validation/cph_w1_smoke/MD.mdp');new=parse(W/'MD.mdp');different={k:{'pH6':old.get(k),'pH7_4':new.get(k)} for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
assert set(different)<=set(policy['allowed_pH_parameter_differences']),different
assert new['lambda-dynamics-simulation-ph']=='7.4' and new['lambda-dynamics-group-type3-state-1-reference-pka']=='7.4'
(W/'matched_parameter_differences.json').write_text(json.dumps(different,indent=2)+'\n')
text=(W/'MD.mdp').read_text();settings={'nsteps':5000,'dt':.002,'define':'-DPOSRES','ref-t':310,'pcoupl':'no','gen-vel':'no','continuation':'yes','nstxout-compressed':100,'nstenergy':10,'nstlog':100,'nstcalcenergy':10,'lambda-dynamics-update-nst':10,'lambda-dynamics-calibration':'no','lambda-dynamics-random-seed':1758410685,'lambda-dynamics-random-vv-seed':-17566410,'constraints':'h-bonds'}
for key,value in settings.items():
    pattern=r'(?m)^\s*'+re.escape(key)+r'\s*=.*$';line=key+' = '+str(value)
    text=re.sub(pattern,line,text) if re.search(pattern,text) else text+'\n'+line+'\n'
(W/'pilot74.mdp').write_text('; MATCHED SHORT PILOT ONLY; NOT GaMD OR PRODUCTION\n'+text)
run('pilot74_grompp',[G,'grompp','-f','pilot74.mdp','-c',D/'warmup6.gro','-t',D/'warmup6.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','pilot74.tpr'])
run('pilot74_mdrun',[G,'mdrun','-deffnm','pilot74','-ntmpi','1','-ntomp','8','-pin','off'])
run('pilot74_lambda',[G,'cphmd','-s','pilot74.tpr','-e','pilot74.edr','-o','pilot74_lambda','-numplot','1'])
run('pilot74_energy',[G,'energy','-f','pilot74.edr','-o','pilot74_energy.xvg'],stdin='Temperature\nPotential\nTotal-Energy\nPressure\n0\n')
run('pilot74_check',[G,'check','-f','pilot74.xtc'])
print('MATCHED_PH7_4_COMMANDS_EXECUTED_REVIEW_REQUIRED',flush=True)
