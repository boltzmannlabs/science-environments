import sys, os, json
sys.path.insert(0, '/home/boltzmann10/lcat_task004/AbFlow')
os.chdir('/home/boltzmann10/lcat_task004/AbFlow')
from data.pdb_utils import AgAbComplex
from evaluation.rmsd import compute_rmsd
import numpy as np

base = '/home/boltzmann10/lcat_task004/run_5bv7_abflow'
ref = json.loads(open(f'{base}/reference/native_5bv7.json').read())
H, L, A = ref['heavy_chain'], ref['light_chain'], ref['antigen_chains']

def ca(cplx, region):
    if region == 'ab':
        xs = []
        for ch in [cplx.get_heavy_chain(), cplx.get_light_chain()]:
            for i in range(len(ch)): xs.append(ch.get_ca_pos(i))
        return np.array(xs)
    cdr = cplx.get_cdr('H3')
    return np.array([cdr.get_ca_pos(i) for i in range(len(cdr))])

mod = AgAbComplex.from_pdb(f'{base}/gen_1shot/5bv7_h3_000.pdb', H, L, A, skip_epitope_cal=True)
gt  = AgAbComplex.from_pdb(f'{base}/reference/native_5bv7.pdb', H, L, A, skip_epitope_cal=True)
for region in ['ab', 'h3']:
    g, p = ca(gt, region), ca(mod, region)
    print(region, 'kabsch-superposed:', round(compute_rmsd(g, p, aligned=False), 4),
          ' in-place(no superposition):', round(compute_rmsd(g, p, aligned=True), 4))
# also: superpose on framework, measure H3 (paper 5.2 text interpretation)
from evaluation.rmsd import kabsch
fw = []
for ch, chm in [(gt.get_heavy_chain(), mod.get_heavy_chain()), (gt.get_light_chain(), mod.get_light_chain())]:
    for i in range(len(ch)):
        if not (95 <= i <= 113 and ch is gt.get_heavy_chain()):
            fw.append((ch.get_ca_pos(i), chm.get_ca_pos(i)))
fwg = np.array([a for a,b in fw]); fwm = np.array([b for a,b in fw])
al_fw, R, t = kabsch(fwg, fwm)
g3, p3 = ca(gt,'h3'), ca(mod,'h3')
print('h3 after framework superposition:', round(float(np.sqrt(((np.array(al_fw)-fwm)**2).sum(-1).mean())),4), '(fw check)')
# transform H3 by framework transform
p3t = (p3 @ R.T) + t if hasattr(R,'T') else None
