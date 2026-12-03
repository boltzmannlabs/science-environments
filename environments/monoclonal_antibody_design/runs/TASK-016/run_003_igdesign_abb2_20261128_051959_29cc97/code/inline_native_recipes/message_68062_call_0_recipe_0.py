from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from pathlib import Path
RUN=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z')
pdb=RUN/'inputs/5J13.pdb'
lines=pdb.read_text().splitlines()
st=PDBParser(QUIET=True).get_structure('x',str(pdb))
seqs={c.id:''.join(seq1(r.get_resname()) for r in c) for c in st[0]}
# SEQRES: polymer sequences from converted coords; IgDesign needs records per chain
three={'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY','H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER','T':'THR','W':'TRP','Y':'TYR','V':'VAL'}
seqres=[]
for ch in ('A','B','C'):
    s=seqs[ch]
    for i in range(0,len(s),13):
        chunk=[three[x] for x in s[i:i+13]]
        seqres.append('SEQRES %3d %1s %4d  %s' % (i//13+1,ch,len(s),' '.join('%3s'%x for x in chunk)))
out=[l for l in lines if not l.startswith('SEQRES')]
# insert SEQRES before first ATOM
idx=next(i for i,l in enumerate(out) if l.startswith('ATOM'))
pdb.write_text('\n'.join(out[:idx]+seqres+out[idx:])+'\n')
print('wrote SEQRES lines',len(seqres))
