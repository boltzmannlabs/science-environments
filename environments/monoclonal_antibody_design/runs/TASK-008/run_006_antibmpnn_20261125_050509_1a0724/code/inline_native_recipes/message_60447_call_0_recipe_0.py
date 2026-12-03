from pathlib import Path
from Bio.SeqUtils import seq1
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
def pdbseq(p,chain='A'):
    s=''
    for line in open(p):
        if line.startswith(('ATOM','HETATM')) and line[21]==chain and line[12:16].strip()=='CA':
            s+=seq1(line[17:20].strip())
    return s
# true ref
cur=None; refseq=''
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>reference_cetuximab_scFv'): cur='ref'
    elif cur=='ref' and not l.startswith('>'): refseq+=l
bref=pdbseq(R1/'structures/reference__scfv_egfr_boltz2.pdb')
eref=pdbseq(R2/'structures/reference_cetuximab_scFv__esmfold.pdb')
print('true ref len',len(refseq))
print('boltz2 ref struct len',len(bref),'==true ref?',bref==refseq)
print('esmfold ref struct len',len(eref),'==true ref?',eref==refseq)
print('true ref[:60] ',refseq[:60])
print('boltz ref[:60] ',bref[:60])
# check s02 structure
s02struct=pdbseq(R1/'structures/cet_008_r1_s02__scfv_egfr_boltz2.pdb')
print('boltz s02 struct == true ref?',s02struct==refseq,'len',len(s02struct))
