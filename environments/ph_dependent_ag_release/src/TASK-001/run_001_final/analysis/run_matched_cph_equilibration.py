"""Resource-guarded matched 1 ns NVT -> checks -> 1 ns NPT preparation.
No GaMD or production fallback. Run once; --resume only resumes intact checkpoints.
"""
from pathlib import Path
import argparse,concurrent.futures,datetime,fcntl,hashlib,json,os,re,shutil,subprocess,sys,traceback
import numpy as np
R=Path(__file__).resolve().parents[1];S=R/'software_validation/cph_stability_pilot';Q=R/'equilibration/matched_cph_1ns';G=R/'tooling/gromacs_cph_install/bin/gmx';PY=Path(sys.executable)
E=os.environ.copy();E.update(OMP_NUM_THREADS='8',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
def write(path,obj):
    temp=path.with_suffix(path.suffix+'.tmp');temp.write_text(json.dumps(obj,indent=2)+'\n');temp.replace(path)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def mdp_update(text,settings):
    for k,v in settings.items():
        key=''.join('[-_]' if c in '-_' else re.escape(c) for c in k);pattern=r'(?m)^\s*'+key+r'\s*=.*$';line=k+' = '+str(v)
        assert len(re.findall(pattern,text))<=1,k
        text=re.sub(pattern,line,text) if re.search(pattern,text) else text+'\n'+line+'\n'
    return text

def command(W,label,args,stdin=None):
    p=subprocess.run([str(G),*args],cwd=W,env=E,input=stdin,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=600)
    (W/(label+'.stdout.log')).write_text(p.stdout)
    if p.returncode:raise RuntimeError(f'{label}: native exit {p.returncode}; inspect {W/(label+".stdout.log")}')
    return p.stdout

def audit(W,stem,tpr,start,end,phase,enforce=True):
    energies='Temperature\nPotential\nTotal-Energy\nPressure\n'+('Density\n' if phase=='NPT' else '')+'0\n'
    command(W,stem+'_energy',['energy','-f',stem+'.edr','-o',stem+'_energy.xvg','-b',str(start),'-e',str(end),'-dp'],energies)
    command(W,stem+'_check',['check','-f',stem+'.xtc'])
    command(W,stem+'_lambda',['cphmd','-s',tpr,'-e',stem+'.edr','-o',stem+'_lambda','-numplot','1'])
    p=subprocess.run([str(PY),str(R/'analysis/analyze_cph_equilibration.py'),'--directory',str(W),'--stem',stem,'--start',str(start),'--end',str(end),'--phase',phase],env=E,capture_output=True,text=True,timeout=600)
    (W/(stem+'_analysis.stdout.log')).write_text(p.stdout+p.stderr)
    if p.returncode:raise RuntimeError(f'{phase} diagnostics execution failed: {W/(stem+"_analysis.stdout.log")}')
    result=json.loads((W/(stem+'_diagnostics.json')).read_text())
    if enforce and not result['all_declared_equilibration_screens_met']:raise RuntimeError(f'{phase} declared health screens not met: {W/(stem+"_diagnostics.json")}')
    return result

def observables(W,stem,tpr,start,end,phase,ph):
    whole=stem+'_'+phase+'_whole.xtc'
    command(W,stem+'_whole',['trjconv','-f',stem+'.xtc','-s',tpr,'-o',whole,'-pbc','whole','-b',str(start),'-e',str(end)],'System\n')
    p=subprocess.run([str(PY),str(R/'analysis/calculate_equilibration_observables.py'),'--trajectory',str(W/whole),'--output',str(W/(phase+'_coordinate_timeseries.csv')),'--phase',phase,'--pH',str(ph)],env=E,capture_output=True,text=True,timeout=600)
    (W/(phase+'_observables.stdout.log')).write_text(p.stdout+p.stderr)
    if p.returncode:raise RuntimeError(f'{phase} observable analysis failed: {W/(phase+"_observables.stdout.log")}')
    record=json.loads((W/(phase+'_coordinate_timeseries.json')).read_text());assert abs(record['first_time_ps']-start)<1e-3 and abs(record['last_time_ps']-end)<1e-3

def dynamics(W,phase,tpr,stem,restart):
    args=[str(G),'mdrun','-s',tpr,'-deffnm',stem,'-cpt','5','-ntmpi','1','-ntomp','8','-pin','off']
    if restart:args+=['-cpi',stem+'.cpt','-append']
    guard=[str(PY),str(R/'analysis/run_resource_guarded.py'),'--log',str(W/(phase+'_mdrun.stdout.log')),'--seconds',str(7*24*3600),'--',*args]
    with (W/(phase+'_supervisor.stdout.log')).open('a') as out:
        result=subprocess.run(guard,cwd=W,env=E,stdout=out,stderr=subprocess.STDOUT)
    if result.returncode:raise RuntimeError(f'{phase} exited {result.returncode}; no dependent stage or automatic retry: {W/(phase+"_mdrun.stdout.log")}')

def prepare_npt(W,stem):
    p=subprocess.run([str(R/'tooling/cph_edr_last'),str(W/(stem+'.edr'))],capture_output=True,text=True,check=True);state=json.loads(p.stdout)
    assert len(state['coordinates'])==82 and abs(state['time_ps']-1010)<1e-5,state['time_ps']
    write(W/'nvt_final_lambda_state_native.json',state)
    text=(W/(stem+'.mdp')).read_text();settings={'nsteps':int(round(1000/.002)),'init-step':int(round(state['time_ps']/.002)),'tinit':0,'pcoupl':'C-rescale','pcoupltype':'isotropic','ref-p':1.0,'tau-p':5.0,'compressibility':4.5e-5,'refcoord-scaling':'com','continuation':'yes','gen-vel':'no'};n=0;transferred=[]
    for line in text.splitlines():
        m=re.match(r'(lambda-dynamics-atom-set\d+-initial-lambda)\s*=\s*([^;]+)',line.strip())
        if m:
            size=len(m.group(2).split());values=state['coordinates'][n:n+size];settings[m.group(1)]=' '.join(format(v,'.9g') for v in values);transferred.extend(float(v) for v in settings[m.group(1)].split());n+=size
    assert n==82 and np.array_equal(np.array(state['coordinates'],dtype=np.float32),np.array(transferred,dtype=np.float32))
    (W/'npt.mdp').write_text(mdp_update(text,settings))
    write(W/'ensemble_handoff.json',{'physical_state':'grompp -t NVT checkpoint','protonation_coordinates':'Native full-precision EDR coordinates; float32 round-trip exact; no clipping, charge normalization or artificial occupancy assignment','lambda_momenta':'Native seeded initialization at NPT boundary; NOT continuous CpH checkpoint dynamics','NVT_to_NPT_not_a_production_transition':True,'checkpoint_algorithm_limitation_test':str(R/'software_validation/cph_restart_canary/verification.json')})
    command(W,'npt_grompp',['grompp','-f','npt.mdp','-c',stem+'.gro','-t',stem+'.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','npt.tpr'])

def case(ph,stem,source,resume):
    W=Q/('pH'+str(ph));W.mkdir(exist_ok=True);status=W/'status.json';state={'pH':ph,'phase':'PREPARATION','production':False,'GaMD':False}
    def update(**kw):state.update(kw,utc=datetime.datetime.now(datetime.timezone.utc).isoformat());write(status,state);print(json.dumps(state),flush=True)
    try:
        if status.exists():
            previous=json.loads(status.read_text())
            if previous.get('state')=='COMPLETE':return previous
            if previous.get('state')=='FAILED':raise RuntimeError('A prior failure requires diagnosis, not automatic checkpoint replay')
            assert resume,'Existing work requires --resume'
        if not (W/'prepared.json').exists():
            copied={}
            names=[stem+suffix for suffix in ['.log','.edr','.xtc','.cpt','.gro','.tpr','.mdp']]+['topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','phneutral.pdb','index.ndx']
            for name in names:shutil.copy2(source/name,W/name);copied[name]=sha(source/name)
            shutil.copytree(source/'charmm36-mar2019-cphmd.ff',W/'charmm36-mar2019-cphmd.ff')
            command(W,'nvt_extend',['convert-tpr','-s',stem+'.tpr','-extend','1000','-o','nvt.tpr'])
            (W/(stem+'.mdp')).write_text(mdp_update((source/(stem+'.mdp')).read_text(),{'nsteps':int(round(1010/.002))}))
            write(W/'prepared.json',{'source_directory':str(source),'copied_input_sha256':copied,'NVT_additional_ps':1000,'NVT_end_time_ps':1010,'NPT_additional_ps':1000,'NPT_end_time_ps':2010,'copy_isolation':'Original pilot outputs are never appended to or overwritten'})
        if not (W/'NVT_accepted.json').exists():
            update(state='RUNNING_OR_RESOURCE_WAIT',phase='NVT',requested_duration_ps=1000)
            dynamics(W,'NVT','nvt.tpr',stem,True)
            update(state='CHECKING',phase='NVT')
            result=audit(W,stem,'nvt.tpr',10.,1010.,'NVT');write(W/'NVT_accepted.json',result)
        if not (W/'NVT_coordinate_timeseries.json').exists():observables(W,stem,'nvt.tpr',10.,1010.,'NVT',ph)
        if not (W/'npt.tpr').exists():prepare_npt(W,stem)
        if not (W/'NPT_accepted.json').exists():
            update(state='RUNNING_OR_RESOURCE_WAIT',phase='NPT',requested_duration_ps=1000)
            dynamics(W,'NPT','npt.tpr','npt',(W/'npt.cpt').exists())
            update(state='CHECKING',phase='NPT')
            result=audit(W,'npt','npt.tpr',1010.,2010.,'NPT');write(W/'NPT_accepted.json',result)
        if not (W/'NPT_coordinate_timeseries.json').exists():observables(W,'npt','npt.tpr',1010.,2010.,'NPT',ph)
        update(state='COMPLETE',phase='PREPARATION_COMPLETE',additional_equilibration_ns=2,production_ns=0,next_scientific_stage='Blocked: no verified coupled constant-pH/GaMD implementation and reweighting; no substitute production queued')
    except Exception as error:
        (W/'failure_traceback.log').write_text(traceback.format_exc());update(state='FAILED',error=str(error),dependent_stages='Not launched after failure')
    return state

def main():
    a=argparse.ArgumentParser();a.add_argument('--resume',action='store_true');a.add_argument('--selftest-canary',action='store_true');args=a.parse_args()
    if args.selftest_canary:
        D=R/'software_validation/cph_restart_canary';result=audit(D,'canary_npt_handoff','canary_npt_handoff.tpr',10.4,10.6,'NPT',enforce=False)
        expected=['completed_requested_phase','finite_energies_and_lambdas','lambda_native_bounds','no_LINCS_warning','net_charge_within_XVG_rounding_bound','multistate_simplex_within_XVG_rounding_bound'];assert all(result['gates'][k] for k in expected)
        observables(D,'canary_npt_handoff','canary_npt_handoff.tpr',10.4,10.6,'NPT',6.)
        record={'native_handoff_and_analysis_exercised':True,'expected_CpH_checks_met':expected,'canary_not_equilibrated':not result['all_declared_equilibration_screens_met'],'canary_failed_thermodynamic_screens':[k for k,v in result['gates'].items() if not v],'full_equilibration_gates_unchanged_and_enforced':True};write(D/'analysis_execution_test.json',record);print(json.dumps(record,indent=2));return
    Q.mkdir(parents=True,exist_ok=True)
    lock=(Q/'execution.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    verification=json.loads((S/'verification.json').read_text());assert all(sha(Path(p))==h for p,h in verification['artifact_sha256'].items()),'Pilot input verification changed'
    test=json.loads((R/'software_validation/cph_restart_canary/verification.json').read_text());assert test['NVT_to_NPT_explicit_handoff_tested'] and test['CpH_coordinates_float32_round_trip_exact']
    write(Q/'policy.json',{'scope':'Restrained preparation only, two pHs on one fixed W1 model','pH':[6.0,7.4],'temperature_K':310,'NVT_ps_per_pH':1000,'NPT_ps_per_pH':1000,'physical_pressure_bar':1,'NPT_barostat':'C-rescale','NPT_tau_p_ps':5,'NPT_compressibility_bar_inverse':4.5e-5,'heavy_atom_restraints':'Existing POSRES retained; unchanged original physical reference','CPU_threads_per_case':8,'case_concurrency':2,'checkpoints_minutes':5,'resource_policy':'pause RAM available<3GiB or CPU>98% or GPU free<512MiB; resume RAM>5GiB, CPU<90%, all GPU free>1024MiB','phase_max_wall_days':7,'stop_on_native_failure_or_declared_screen_failure':True,'NVT_temperature_screen':'Last-half mean within 5% of 310 K; finite values, constraints, lambda bounds and charge checks','NPT_additional_screens':'Positive finite density; density half-mean change below 2%; last-half mean pressure within 100 bar of 1 bar. Health screens, NOT thermodynamic convergence proof.','protocol_limitations':'Original diagnostic physical/titration choices retained. Accuracy of temperature-dependent titration calibration and production-model acceptance are not established by these preparation runs.','production':False,'GaMD':False,'after_equilibration':'No scientific-method substitution; mandatory coupled-method production remains unverified','analysis_script_sha256':sha(R/'analysis/analyze_cph_equilibration.py'),'supervisor_pid':os.getpid(),'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
    write(Q/'status.json',{'state':'RUNNING','supervisor_pid':os.getpid(),'cases':['pH6.0/status.json','pH7.4/status.json'],'production_ns':0})
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        futures=[pool.submit(case,6.,'pilot6',S,args.resume),pool.submit(case,7.4,'pilot74',S/'pH7_4',args.resume)];results=[f.result() for f in futures]
    write(Q/'status.json',{'state':'PREPARATION_FINISHED' if all(x['state']=='COMPLETE' for x in results) else 'EXECUTION_STOPPED_ON_RECORDED_FAILURE','cases':results,'production_ns':0,'remaining':'Coupled constant-pH/GaMD, production replicas, reweighted PMFs, sampling support and uncertainty remain uncomputed'})
    if not all(x['state']=='COMPLETE' for x in results):raise SystemExit(1)
if __name__=='__main__':main()
