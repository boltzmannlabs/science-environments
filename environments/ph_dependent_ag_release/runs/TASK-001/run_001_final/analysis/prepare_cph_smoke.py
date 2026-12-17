"""Prepare one bounded W1 CpHMD software smoke test; no production claim."""
from pathlib import Path
import os,subprocess,json,shutil,time,hashlib,argparse
parser=argparse.ArgumentParser();parser.add_argument('--from-step',type=int,default=1);start_step=parser.parse_args().from_step
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_w1_smoke';D.mkdir(parents=True,exist_ok=True)
G=R/'tooling/gromacs_cph_install/bin/gmx';P=R/'tooling/cph_env/bin/phbuilder'
env=os.environ.copy();env.update({'GMXPH_BASEPATH':str(R/'tooling/gromacs_cph_install'),'OMP_NUM_THREADS':'4','OPENBLAS_NUM_THREADS':'4','MKL_NUM_THREADS':'1','GMX_MAXBACKUP':'99'})
env['PATH']=str(G.parent)+os.pathsep+env.get('PATH','')
records=json.loads((D/'preparation_execution.json').read_text()) if (D/'preparation_execution.json').exists() else []
def run(name,args,stdin=None,timeout=120):
    if int(name[:2])<start_step:return ''
    start=time.monotonic();p=subprocess.run([str(x) for x in args],input=stdin,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,cwd=D,env=env,timeout=timeout)
    logfile=D/(name+'.log');attempt=1
    while logfile.exists():attempt+=1;logfile=D/(name+'_attempt'+str(attempt)+'.log')
    logfile.write_text(p.stdout);records.append({'step':name,'log':str(logfile),'command':[str(x) for x in args],'returncode':p.returncode,'elapsed_seconds':time.monotonic()-start,'stdin':stdin})
    (D/'preparation_execution.json').write_text(json.dumps(records,indent=2)+'\n');print(name,'returncode',p.returncode,flush=True)
    if p.returncode!=0:print(p.stdout[-14000:],flush=True);raise SystemExit(p.returncode)
    return p.stdout
source=R/'prepared/clash_rollback/W1_clash_rollback.pdb'
shutil.copy2(source,D/'input_W1.pdb')
policy={'purpose':'Bounded constant-pH software runtime check on one supplied W1 model; not production or GaMD','input':str(source),'input_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'pH':6.0,'temperature_K':310,'planned_MD_steps':100,'timestep_ps':0.002,'planned_time_ps':0.2,'constraints':'h-bonds','positional_restraints':'GROMACS pdb2gmx POSRES heavy-atom restraints for smoke test only','force_field':'phbuilder supplied modified CHARMM36m','water':'force-field TIP3P','salt_mol_L':0.15,'box':'dodecahedron, 1.2 nm solute margin','titration':'phbuilder supplied ASP/GLU/HIS/LYS parameter sets; disulfide CYS remain non-titrating','initial_protonation':'phbuilder auto initialization at pH 6.0; not a sampled occupancy result','terminal_treatment':'pdb2gmx default charged termini at preserved fragment boundaries; test adaptation, not a frozen production choice','GaMD':False,'production_ns_executed':0,'no_pH_ensemble_conclusions':True}
(D/'test_policy.json').write_text(json.dumps(policy,indent=2)+'\n')
run('01_gentopol',[P,'gentopol','-f','input_W1.pdb','-ph','6.0','-groups','ASP GLU HIS LYS'],stdin='0\n')
run('02_pdb2gmx',[G,'pdb2gmx','-f','phset.pdb','-o','processed.pdb','-ff','charmm36-mar2019-cphmd','-water','tip3p','-ignh'])
run('03_box',[G,'editconf','-f','processed.pdb','-o','boxed.pdb','-bt','dodecahedron','-d','1.2'])
run('04_solvate',[G,'solvate','-cp','boxed.pdb','-cs','spc216.gro','-o','solvated.pdb','-p','topol.top'])
run('05_neutralize',[P,'neutralize','-f','solvated.pdb','-conc','0.15'],timeout=180)
run('06_genparams',[P,'genparams','-f','phneutral.pdb','-ph','6.0','-nstout','100'])
print(json.dumps({'directory':str(D),'steps_completed':len(records),'status':'PREPARATION_COMMANDS_COMPLETED_MD_NOT_YET_RUN'},indent=2))
