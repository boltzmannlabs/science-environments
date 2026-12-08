"""Resume the exact WT T1 embedded model; preserve all previous attempts.
Accept stationarity only on consecutive accepted Cartesian optimization iterates
and confirm by an independent reevaluation at identical final coordinates.
"""
from pathlib import Path
import os,sys,json,time,signal,traceback,hashlib
os.environ.setdefault('OMP_NUM_THREADS','6');os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
import cupy as cp
from scipy.optimize import minimize
from scipy.constants import physical_constants,Avogadro
from pyscf import gto,lib
from gpu4pyscf.dft import uks
from gpu4pyscf.qmmm.itrf import add_mm_charges
from dftd3.pyscf import DFTD3Dispersion
from gaussian_embedding_support import enable_gaussian_nuclei
from protein_environment_terms import cross_lj
from bounded_aux_contract import install_gradient_memory_patch
BASE=Path(__file__).resolve().parents[2];OUT=BASE/'continuation_chemistry/T1_embedded_v3';RUN=OUT/'WT_reference_resume';RUN.mkdir(exist_ok=True)
if (RUN/'result.json').exists() or (RUN/'attempt_error.json').exists():raise SystemExit('Resume attempt already recorded; inspect/reuse.')
x=json.loads((OUT/'model.json').read_text());env=np.load(OUT/'environment.npz');source=OUT/'stationarity_refinement/latest.chk';initial=np.load(OUT/'stationarity_refinement/latest.npz');p0=initial['xyz_A'].copy();free=x['free_indices_zero_based'];fixed=x['fixed_indices_zero_based']
check=lib.chkfile.load_mol(str(source));assert np.max(np.abs(check.atom_coords(unit='Angstrom')-p0))<1e-8
lib.num_threads(6);enable_gaussian_nuclei();install_gradient_memory_patch()
B=physical_constants['Bohr radius'][0]*1e10;K=physical_constants['Hartree energy'][0]*Avogadro/1000
start=time.monotonic();dm=cp.asarray(lib.chkfile.load(str(source),'scf/dm'));history=[];accepted=[];cache={};lastpos=None
mask=np.abs(env['charges_primary_e'])>1e-12
class StationaryAccepted(Exception):pass

def dump(name,v):(RUN/name).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def timeout(*args):raise TimeoutError('WT T1 resumed Cartesian optimization reached its 1800-second budget')
signal.signal(signal.SIGALRM,timeout);signal.alarm(1800)
point=p0/B

def evaluate(flat,recheck=False):
    global dm,lastpos
    p=point.copy();p[free]=flat.reshape(-1,3);lastpos=p
    m=gto.M(atom=[(a['element'],r) for a,r in zip(x['quantum_atoms'],p)],unit='Bohr',basis='def2-SVP',charge=1,spin=1,verbose=0,max_memory=8000)
    f=uks.UKS(m).density_fit();f.xc='B3LYP';f.grids.level=3;f.conv_tol=1e-9;f.max_cycle=150
    f=add_mm_charges(f,env['xyz_A'][mask],env['charges_primary_e'][mask],radii=np.full(int(mask.sum()),.8),unit='Angstrom')
    f.chkfile=str(RUN/'scf_cycle.chk');lib.chkfile.save_mol(m,f.chkfile)
    energy=float(f.kernel(dm0=dm));assert f.converged
    dm=f.make_rdm1();de,dg,_=DFTD3Dispersion(m,xc='B3LYP',version='d3bj',atm=False).kernel()
    lj,lg=cross_lj(p*B,env['xyz_A'],env['sigma_cross_A'],env['epsilon_cross_kJ_mol']);energy+=float(de)+lj/K
    g=np.asarray(f.nuc_grad_method().kernel())+np.asarray(dg)+lg*B/K
    s2,_=f.spin_square();norm=float(np.linalg.norm(g[free],axis=1).max());rms=float(np.sqrt(np.mean(np.sum(g[free]**2,axis=1))))
    row={'evaluation':len(history)+1,'energy_Eh':energy,'SCF_converged':bool(f.converged),'S_squared':float(s2),'free_max_atom_norm_Eh_Bohr':norm,'free_atom_rms_Eh_Bohr':rms,'raw_stationarity_passed':bool(norm<4.5e-4 and rms<3e-4),'final_reevaluation':recheck,'wall_seconds':time.monotonic()-start}
    history.append(row);cache[flat.tobytes()]=(row,g.copy(),p.copy())
    with (RUN/'history.jsonl').open('a') as h:h.write(json.dumps(row)+'\n')
    np.savez_compressed(RUN/'latest.npz',xyz_A=p*B,gradient_Eh_Bohr=g)
    lib.chkfile.save_mol(m,str(RUN/'latest.chk'));lib.chkfile.dump(str(RUN/'latest.chk'),'scf/dm',dm.get())
    (RUN/'latest.xyz').write_text(str(len(p))+'\nWT T1 embedded reference diagnostic only\n'+''.join(f"{a['element']} {v[0]:.10f} {v[1]:.10f} {v[2]:.10f}\n" for a,v in zip(x['quantum_atoms'],p*B)))
    print(json.dumps(row),flush=True)
    return energy,g[free].ravel()

def callback(flat):
    row,g,p=cache[flat.tobytes()]
    accepted.append(dict(row,accepted_iteration=len(accepted)+1,maximum_step_from_previous_A=None if len(accepted)==0 else float(np.max(np.linalg.norm(p*B-callback.previous,axis=1)))))
    callback.previous=p*B
    dump('accepted_iterates.json',accepted)
    if len(accepted)>=2 and all(v['raw_stationarity_passed'] for v in accepted[-2:]):
        callback.final=flat.copy();raise StationaryAccepted('Two consecutive accepted Cartesian iterates passed unchanged raw-gradient gates')
callback.previous=None;callback.final=None
try:
    dump('execution_contract.json',{'source_checkpoint':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'maximum_seconds':1800,'maximum_iterations':40,'maximum_evaluations':60,'acceptance':'Two consecutive accepted Cartesian iterates with maximum free atom gradient norm <4.5e-4 and atom RMS <3e-4 Eh/Bohr, plus independent final reevaluation. These are stationarity diagnostics, not WT force field validation.','same_model_and_boundaries_as_v3':True,'Cu_donor_restraints':False})
    try:
        opt=minimize(evaluate,point[free].ravel(),method='L-BFGS-B',jac=True,callback=callback,options={'gtol':1e-4,'ftol':1e-13,'maxiter':40,'maxfun':60,'maxls':15})
        final=opt.x;reason=str(opt.message)
    except StationaryAccepted as exc:
        final=callback.final;reason=str(exc)
    e,g=evaluate(final,recheck=True);row=history[-1];p=lastpos*B
    passed=bool(row['raw_stationarity_passed'] and len(accepted)>=2 and all(v['raw_stationarity_passed'] for v in accepted[-2:]))
    result=dict(row,T1_conditional_stationarity_accepted=passed,termination=reason,accepted_iterations=len(accepted),evaluations=len(history),fixed_atom_shift_from_resume_start_A=float(np.linalg.norm(p[fixed]-p0[fixed],axis=1).max()),Cu_donor_distances_A={str(d['residue'])+':'+d['atom']:float(np.linalg.norm(p[d['index']]-p[x['copper_index']])) for d in x['donors']},parameter_set_ready=False,whole_WT_preparation_passed=False,cost={'wall_seconds':time.monotonic()-start,'CPU_threads':6,'GPU_count':1,'external_service_submissions':0,'local_monetary_cost':None},limitations=['Conditional frozen-environment stationary geometry is not a Hessian-verified minimum or validated holo chemical model','No TNC parameterization or consistent transferable whole-residue charge/bond/angle set','No mutant preparation or production MD authorized by T1 stationarity alone'])
    dump('result.json',result);print(json.dumps(result,indent=2))
except Exception as exc:
    dump('attempt_error.json',{'exception':type(exc).__name__,'message':str(exc),'wall_seconds':time.monotonic()-start,'completed_evaluations':len(history),'accepted_iterations':len(accepted),'parameter_set_ready':False,'whole_WT_preparation_passed':False})
    traceback.print_exc();sys.exit(1)
finally:signal.alarm(0)
