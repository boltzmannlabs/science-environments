"""Bounded high-spin WT TNC electronic feasibility preflight, not optimization."""
from pathlib import Path
import os,sys,json,time,signal,traceback
os.environ.setdefault('OMP_NUM_THREADS','6');os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
import cupy as cp
from pyscf import gto,lib
from gpu4pyscf.dft import uks
from dftd3.pyscf import DFTD3Dispersion
BASE=Path(__file__).resolve().parents[2];OUT=BASE/'continuation_chemistry/TNC_reference_preflight_v1'
if (OUT/'result.json').exists() or (OUT/'attempt_error.json').exists():raise SystemExit('Preflight already recorded; inspect/reuse.')
x=json.loads((OUT/'model.json').read_text());start=time.monotonic();lib.num_threads(6);cycles=[]
def dump(n,v):(OUT/n).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def timeout(*args):raise TimeoutError('TNC quartet electronic preflight reached its 1200-second bound')
signal.signal(signal.SIGALRM,timeout);signal.alarm(1200)
try:
 m=gto.M(atom=str(OUT/'initial.xyz'),unit='Angstrom',basis='def2-SVP',charge=x['charge'],spin=x['spin_2S_preflight'],verbose=4,output=str(OUT/'electronic_structure.log'),max_memory=10000)
 assert m.nelectron==x['electron_count']
 free,total=cp.cuda.runtime.memGetInfo();dump('resources.json',{'basis_functions':m.nao_nr(),'GPU_free_bytes':int(free),'GPU_total_bytes':int(total),'threads':6,'RAM_budget_MB':10000})
 f=uks.UKS(m).density_fit();f.xc='B3LYP';f.grids.level=3;f.conv_tol=1e-8;f.max_cycle=100;f.chkfile=str(OUT/'scf_cycle.chk');lib.chkfile.save_mol(m,f.chkfile)
 def callback(env):
    row={'cycle':int(env['cycle'])+1,'energy_Eh':float(env['e_tot']),'wall_seconds':time.monotonic()-start};cycles.append(row)
    with (OUT/'SCF_history.jsonl').open('a') as h:h.write(json.dumps(row)+'\n')
 f.callback=callback
 energy=float(f.kernel());s2,mult=f.spin_square()
 if not f.converged:raise RuntimeError('TNC high-spin SCF not converged; no force-field claim.')
 de,dg,_=DFTD3Dispersion(m,xc='B3LYP',version='d3bj',atm=False).kernel()
 dm=f.make_rdm1().get();overlap=m.intor_symmetric('int1e_ovlp');aspin=np.einsum('ij,ji->i',dm[0]-dm[1],overlap);spin=[float(aspin[a:b].sum()) for _,_,a,b in m.aoslice_by_atom()]
 lib.chkfile.save_mol(m,str(OUT/'converged.chk'));lib.chkfile.dump(str(OUT/'converged.chk'),'scf/dm',dm)
 result={'SCF_converged':bool(f.converged),'method':x['method'],'atom_count':m.natm,'basis_functions':m.nao_nr(),'charge':m.charge,'electron_count':m.nelectron,'preflight_multiplicity':4,'S_squared':float(s2),'energy_Eh':energy,'D3BJ_energy_Eh':float(de),'energy_with_D3BJ_Eh':float(energy+de),'Cu_Mulliken_spin_populations':{str(r):spin[i] for r,i in x['copper_indices'].items()},'atomic_Mulliken_spin_populations':spin,'SCF_cycles':len(cycles),'cost':{'wall_seconds':time.monotonic()-start,'CPU_threads':6,'GPU_count':1,'external_service_submissions':0,'local_monetary_cost':None},'physical_TNC_state_selected':False,'geometry_optimized':False,'Hessian_calculated':False,'parameter_set_ready':False,'whole_WT_preparation_passed':False,'limitations':['A converged high-spin quartet is only an electronic feasibility reference, not proof of the physiological TNC spin state','Broken-symmetry doublet, protonation alternatives, protein environment and SCF stability not compared','Spin populations are basis-dependent diagnostics, not formal oxidation-state measurements','No ligand-retention or stability conclusion from fixed-geometry single-point energy']}
 dump('result.json',result);print(json.dumps({k:v for k,v in result.items() if k!='atomic_Mulliken_spin_populations'},indent=2))
except Exception as exc:
 dump('attempt_error.json',{'exception':type(exc).__name__,'message':str(exc),'wall_seconds':time.monotonic()-start,'completed_SCF_cycles':len(cycles),'parameter_set_ready':False,'whole_WT_preparation_passed':False});traceback.print_exc();sys.exit(1)
finally:signal.alarm(0)
