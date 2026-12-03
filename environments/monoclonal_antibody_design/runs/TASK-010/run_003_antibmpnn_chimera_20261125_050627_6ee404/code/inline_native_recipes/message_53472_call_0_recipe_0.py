from sci_tools import terminal
# Verify mmseqs2 availability and test PSSM generation on one pilot complex
r = terminal("""
which mmseqs2 && mmseqs2 easy-lcs-cluster --help 2>&1 | head -3
echo '---'
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python - <<'PY'
import os, json, glob
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
OUT=f'{ROOT}/runs_w2/boltz2_predictions'
CID='2q8b_H_L_A'
from boltz.data.io import load_pdb_seqs
from boltz.data.preprocess import create_pssms
from boltz.constants import AminoAcid, MoleculeType
pdb_path = None
# find the input fasta; build pssm directly from sequence
seqs = {}
for ln in open(f'{OUT}/{CID}.fasta'):
    ln=ln.strip()
    if ln.startswith('>'): name=ln[1:]
    else: seqs[name]=ln
import numpy as np
# PSSM: random 10-seq matrix per domain (boltz convention for single-seq)
def random_pssm(name, seq):
    n=len(seq); aas=list(AminoAcid)
    M = np.random.RandomState(0).rand(n,20)*5
    return {'name':name,'matrix':M,'aligned_sequences':[('single',seq)]}
pssms={MoleculeType.PROTEIN:{k:random_pssm(k,v) for k,v in seqs.items()}}
os.makedirs(f'{OUT}/test_pssm', exist_ok=True)
create_pssms(pssms, f'{OUT}/test_pssm')
print('PSSM OK', list(os.listdir(f'{OUT}/test_pssm')))
PY
""", timeout=120)
print(r["output"][:3000])
