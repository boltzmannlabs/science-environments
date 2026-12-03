# Critical pilot verdict: check sequences AND coordinates of all 8 samples vs masked input
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
AA3TO1={"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
def parse(path):
    atoms=[]
    for l in open(path):
        if l.startswith('ATOM'):
            atoms.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),float(l[30:38]),float(l[38:46]),float(l[46:54])))
    return atoms
import numpy as np, glob
ref=parse(NEW+'/runs/s2_agcdr/out/reference/input_structure.pdb')
ref_vh=[a for a in ref if a[0]=='A']
refseq=''.join(AA3TO1.get(a[3],'X') for a in ref_vh if a[2]=='CA')
refcoords=np.array([[a[4],a[5],a[6]] for a in ref_vh if a[2]=='CA'])
for f in sorted(glob.glob(NEW+'/runs/s2_agcdr/out/generated_structures/generated_sample_*.pdb')):
    m=parse(f)
    mvh=[a for a in m if a[0]=='A']
    seq=''.join(AA3TO1.get(a[3],'X') for a in mvh if a[2]=='CA')
    co=np.array([[a[4],a[5],a[6]] for a in mvh if a[2]=='CA'])
    seqsame=seq==refseq
    coordmax=float(np.abs(co-refcoords).max()) if co.shape==refcoords.shape else None
    # max CA displacement
    if co.shape==refcoords.shape:
        disp=np.linalg.norm(co-refcoords,axis=1)
        print(f.split('/')[-1],'seq_same:',seqsame,'max_CA_disp: %.3f'%disp.max(),'mean: %.3f'%disp.mean(),'n_moved>1A:',int((disp>1.0).sum()))
    else:
        print(f.split('/')[-1],'shape mismatch')
