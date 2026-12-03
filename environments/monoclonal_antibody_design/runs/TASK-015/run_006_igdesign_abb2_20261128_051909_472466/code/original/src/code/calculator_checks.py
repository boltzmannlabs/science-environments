#!/usr/bin/env python3
"""Rigorous Kabsch/regional-RMSD self-tests for the alternatives phase.

Two independent nontrivial tests, run BEFORE any native/candidate measurement:
  (a) known proper rigid rotation+translation of identical coordinates ->
      framework fit recovers the transform; all regional RMSD ~ 0.
  (b) perturb ONE held-out CDR backbone atom by a known displacement d while
      keeping the fit-framework atoms untouched -> known NONZERO regional RMSD.
      For N backbone atoms in that region with one displaced by vector d after
      the common framework-fit transform, expected RMSD = |d|/sqrt(N).
  Plus sequence/chain-role echo checks against the native reference.

No scientific candidate result is produced or interpreted here.
"""
import json, math, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent.parent   # code->src->phase->run root
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation')
from structural_metrics import superpose_all, regional_rmsds

PHASE = ROOT/'alternatives_20261128T170632Z'
nat = json.loads((PHASE/'src/inputs/native_cdrs.json').read_text())
NAT_VH, NAT_VL = nat['vh_119'], nat['vl_108']

# Framework/CFR maps (0-based on VH119 + VL108 concatenated backbone-atom array)
VH_CDR0 = [(25,32),(50,57),(96,107)]
VL_CDR_1B = [(24,34),(50,56),(89,97)]
REG = {'HCDR1':list(range(25,33)), 'HCDR2':list(range(50,58)), 'HCDR3':list(range(96,108))}
BB = ('N','CA','C','O'); NATOMS = len(BB)

def idx(poslist, offset=0):
    return [offset + 4*i + j for i in poslist for j in range(NATOMS)]

def make_synthetic(n_vh=119, n_vl=108, seed=0):
    rng = np.random.default_rng(seed)
    return rng.normal(size=((n_vh+n_vl)*4, 3)) * 10.0

def fit_idx(n_vh=119):
    vh_fw=[i for i in range(n_vh) if not any(a<=i<=b for a,b in VH_CDR0)]
    vl_fw=[i-1 for i in range(1,109) if not any(a<=i<=b for a,b in VL_CDR_1B)]
    return idx(vh_fw) + idx(vl_fw, offset=4*n_vh)

def proper_transform(rng):
    # random proper rotation via QR with det correction
    q,r = np.linalg.qr(rng.normal(size=(3,3)))
    q = q @ np.diag([1.,1.,np.sign(np.linalg.det(q))])
    return q, rng.normal(size=3)*5.0

def run():
    rng = np.random.default_rng(170632)
    ref = make_synthetic(seed=1)
    F = fit_idx()
    region_idx = {k: idx(v) for k,v in REG.items()}
    out = {'test_a_rigid':{}, 'test_b_perturbation':{}, 'echo':{}, 'tolerances':{}}

    # ---- Test A: proper rigid transform must give ~0 regional RMSD after fit
    R,t = proper_transform(rng)
    rigid = ref @ R.T + t
    fit_rmsd, aligned = superpose_all(rigid, ref, F)
    rms = regional_rmsds(aligned, ref, region_idx, union_name='HCDR123')
    out['test_a_rigid'] = {'fit_rmsd':fit_rmsd, 'regional_rmsds':{k:float(v) for k,v in rms.items()},
                           'max_region':float(max(rms.values()))}
    assert fit_rmsd < 1e-8 and max(rms.values()) < 1e-8, out['test_a_rigid']
    out['test_a_rigid']['result']='PASS (RMSD ~0 after exact rigid transform; nontrivial transform applied)'

    # ---- Nontriviality guard: the transform actually moved coordinates
    moved = float(np.sqrt(np.mean(np.sum((rigid-ref)**2,axis=1))))
    assert moved > 1.0, moved
    out['test_a_rigid']['pre_fit_displacement_RMSD']=moved

    # ---- Test B: perturb ONE held-out HCDR3 CA (backbone atom index CA = 1)
    # by known vector d; framework fit atoms unchanged. Expected |d|/sqrt(N_hcdr3_atoms).
    h3 = region_idx['HCDR3']
    N = len(h3)
    target = h3[10*4+1]   # 11th HCDR3 residue CA (0-based index 10)
    assert target not in set(F), 'perturbed atom must be held out from fit'
    dvec = np.array([1.5,-2.0,0.7]); dnorm = float(np.linalg.norm(dvec))
    pert = ref.copy(); pert[target] = pert[target] + dvec
    fit_b, aligned_b = superpose_all(pert, ref, F)
    rms_b = regional_rmsds(aligned_b, ref, region_idx, union_name='HCDR123')
    expected = dnorm/math.sqrt(N)
    out['test_b_perturbation'] = {'perturbed_atom':'VH HCDR3 residue 13 CA','d_vector':dvec.tolist(),
      'd_norm_A':dnorm,'n_region_atoms':N,'expected_rmsd_A':expected,
      'observed_rmsd':{k:float(v) for k,v in rms_b.items()},
      'framework_fit_rmsd':fit_b}
    # Framework fit must stay ~0 (perturbed atom outside fit)
    assert fit_b < 1e-8, fit_b
    # HCDR3 regional RMSD must equal the analytic expectation to tight tolerance
    assert abs(rms_b['HCDR3']-expected) < 1e-9, (rms_b['HCDR3'],expected)
    # Other CDRs untouched -> ~0
    assert rms_b['HCDR1']<1e-8 and rms_b['HCDR2']<1e-8, rms_b
    out['test_b_perturbation']['result']='PASS (known nonzero regional RMSD = |d|/sqrt(N); framework unchanged)'

    # ---- Sequence/chain-role echo (frozen native identity)
    out['echo']={'vh_len':len(NAT_VH),'vl_len':len(NAT_VL),
                 'vh_prefix':NAT_VH[:30],'vl_prefix':NAT_VL[:30],
                 'hcdr3_native':nat['hcdr3'],'hcdr1_native':nat['hcdr1'],'hcdr2_native':nat['hcdr2']}
    assert len(NAT_VH)==119 and len(NAT_VL)==108
    assert nat['hcdr3']=='TVVFYGEPYFPY'
    out['echo']['result']='PASS (VH119/VL108 and native CDR identity)'

    # Freeze tolerances BEFORE any measurement (declared, not fitted)
    out['tolerances']={'rigid_identity_max_region_A':1e-6,'framework_fit_A':1e-6,
      'perturbation_expectation_abs_error_A':1e-9,'native_control_perCDR_A':0.50,'native_control_Fv_A':0.30,
      'basis':'Analytic Kabsch identity + |d|/sqrt(N); native band pre-frozen from prior amendment, not fitted here'}
    p = PHASE/'research/calculator_checks.json'
    p.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({'test_a':out['test_a_rigid']['result'],'max_region':out['test_a_rigid']['max_region'],
      'test_b':out['test_b_perturbation']['result'],'expected':expected,'observed':rms_b['HCDR3'],
      'echo':out['echo']['result'],'written':str(p)}, indent=2))

if __name__=='__main__':
    run()
