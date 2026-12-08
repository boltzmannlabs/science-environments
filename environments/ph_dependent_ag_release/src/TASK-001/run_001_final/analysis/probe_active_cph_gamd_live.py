"""Bounded, active-CpH/fixed-GaMD diagnostics on copies of accepted NPT states.
This is not GaMD training or production. Original trajectories remain immutable.
"""
from pathlib import Path
import csv,hashlib,json,os,re,shutil,subprocess,sys
import numpy as np
import run_matched_cph_equilibration as helper
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_live_probe';D.mkdir(exist_ok=True);G=R/'tooling/gromacs_cph_live_install/bin/gmx';LIB=R/'tooling/experimental_cph_gamd_live/libcph_gamd_fixed_test.so'
assert not (D/'verification.json').exists()
helper.G=G;helper.E['LD_LIBRARY_PATH']=str(R/'tooling/gromacs_cph_live_install/lib')+os.pathsep+os.environ.get('LD_LIBRARY_PATH','')
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
policy={'scope':'One ps active constant-pH plus fixed torsional GaMD per pH, restarting copied native NPT checkpoints','pH':[6.,7.4],'temperature_K':310,'timestep_ps':.002,'hydrogen_bond_constraints_retained':True,'native_NPT_and_reference_restraints_retained':True,'Gamma_parameters':'Test-only: E = measured final torsion energy + 1000 kJ/mol; k=0.0002 mol/kJ; NOT trained GaMD parameters','must_meet':['native zero exit','finite energies and lambda values','native lambda bounds','no LINCS warning','charge and simplex conservation within export precision','target-temperature diagnostic','native step/time trace completeness','nonzero bias and changing protonation coordinates'],'not_claimed':['One ps cannot establish pressure equilibration or titration accuracy','No production, adaptive statistics, Gaussian reweighting qualification or restart continuity qualification'],'production_gate_open':False}
(D/'policy.json').write_text(json.dumps(policy,indent=2)+'\n');results=[]
for ph in [6.,7.4]:
 S=R/'equilibration/matched_cph_1ns'/('pH'+str(ph));W=D/('pH'+str(ph));W.mkdir(exist_ok=True)
 source_names=['npt'+s for s in ['.log','.edr','.xtc','.cpt','.gro']]+['topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','phneutral.pdb','index.ndx']
 hashes={name:sha(S/name) for name in source_names}
 for name in source_names:shutil.copy2(S/name,W/name)
 shutil.copytree(S/'charmm36-mar2019-cphmd.ff',W/'charmm36-mar2019-cphmd.ff')
 mdp=helper.params(S/'npt.mdp') if hasattr(helper,'params') else {}
 text=(S/'npt.mdp').read_text();params={}
 for line in text.splitlines():
  line=line.split(';')[0]
  if '=' in line:k,v=line.split('=',1);params[k.strip().replace('_','-')]=v.strip()
 assert params['constraints']=='h-bonds' and params['lambda-dynamics-calibration']=='no' and params['pcoupl'].lower()=='c-rescale'
 dt=float(params['dt']);start_step=int(params['init-step'])+int(params['nsteps']);end_step=start_step+int(round(1./dt));assert abs(start_step*dt-2010)<1e-6
 settings={'nsteps':int(params['nsteps'])+int(round(1./dt)),'nstcalcenergy':1,'nstenergy':100,'nstlog':100,'nstxout-compressed':100}
 (W/'npt.mdp').write_text(helper.mdp_update(text,settings))
 helper.command(W,'end_torsion_reference',['energy','-f',str(S/'npt.edr'),'-o','end_torsion_reference.xvg','-b','2010','-e','2010','-dp'],'Proper-Dih.\nImproper-Dih.\nCMAP-Dih.\n0\n')
 lines=(W/'end_torsion_reference.xvg').read_text().splitlines();data=np.array([[float(x) for x in line.split()] for line in lines if line.strip() and not line.startswith(('@','#'))]);assert data.shape==(1,4);reference=float(data[0,1:].sum());threshold=reference+1000.;spring=.0002
 (W/'cph-gamd-fixed-test.in').write_text(f'FIXED_TORSION_TEST_V1 {threshold:.17g} {spring:.17g}\n')
 helper.command(W,'live_grompp',['grompp','-f','npt.mdp','-c','npt.gro','-t','npt.cpt','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','live.tpr'])
 env=helper.E.copy();env.update(LD_PRELOAD=str(LIB),SCI_CPH_GAMD_FIXED_TEST='1')
 command=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(W/'live_mdrun.stdout.log'),'--seconds','900','--',str(G),'mdrun','-s','live.tpr','-deffnm','npt','-cpi','npt.cpt','-append','-cpt','.1','-ntmpi','1','-ntomp','8','-pin','off']
 with (W/'live_supervisor.log').open('w') as f:p=subprocess.run(command,cwd=W,env=env,stdout=f,stderr=subprocess.STDOUT)
 assert p.returncode==0,f'Native live test failed; inspect {W}'
 diagnosis=helper.audit(W,'npt','live.tpr',2010.,2011.,'NPT',enforce=False)
 required=['completed_requested_phase','last_half_temperature_mean_within_5pct','finite_energies_and_lambdas','lambda_native_bounds','no_LINCS_warning','net_charge_within_XVG_rounding_bound','multistate_simplex_within_XVG_rounding_bound']
 assert all(diagnosis['gates'][k] for k in required),diagnosis['gates']
 trace=list(csv.DictReader((W/'cph-gamd-fixed-evaluations.csv').open()));steps=np.array([int(row['step']) for row in trace]);times=np.array([float(row['time_ps']) for row in trace]);assert np.array_equal(steps,np.arange(start_step,end_step+1));assert np.allclose(times,steps*dt,atol=1e-6,rtol=0)
 bias=np.array([float(row['boost_kJ_mol']) for row in trace]);assert np.isfinite(bias).all() and (bias>=0).all() and (bias>0).any()
 lam=np.loadtxt(W/'npt_lambda_timeseries.csv',delimiter=',',skiprows=1);assert lam.shape[1]==83;changed=int(np.sum(np.ptp(lam[:,1:],axis=0)>1e-4));assert changed>0
 assert all(sha(S/name)==h for name,h in hashes.items()),'Original accepted inputs changed'
 result={'pH':ph,'active_duration_ps':1.,'native_gamma_trace_rows':len(trace),'first_step':int(steps[0]),'last_step':int(steps[-1]),'native_step_and_time_synchronized_for_this_probe':True,'protonation_coordinates_with_recorded_variation':changed,'total_lambda_coordinates':82,'bias_min_kJ_mol':float(bias.min()),'bias_max_kJ_mol':float(bias.max()),'required_software_safety_screens_met':True,'all_long_equilibration_screens_met':diagnosis['all_declared_equilibration_screens_met'],'temperature_last_half_mean_K':diagnosis['temperature_last_half_mean_K'],'source_files_unchanged':True,'production_gate_open':False}
 (W/'verification.json').write_text(json.dumps(result,indent=2)+'\n');results.append(result);print(json.dumps(result),flush=True)
(D/'verification.json').write_text(json.dumps({'scope':'Bounded active-CpH/fixed-GaMD diagnostics only','cases':results,'production_gate_open':False,'pending':['Trajectory restart validation with bias/protonation records','Adaptive GaMD training/freeze and reweighting/Gaussianity','Production-model/titration acceptance']},indent=2)+'\n')
