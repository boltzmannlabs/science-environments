import hashlib
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open(B/"src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],[]).append(AA[ln[17:20].strip()])
H123="".join(seqs["H"]); L107="".join(seqs["L"]); mine=H123+"GGGGSGGGGSGGGGS"+L107
fa={}
for l in open(B/"results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
    if l.startswith(">"): cur=l[1:].split()[0]; fa[cur]=""
    else: fa[cur]+=l.strip()
ref=fa["reference_golden-gecko-stone"]
print("len mine", len(mine), "len fasta", len(ref), "EQUAL:", mine==ref)
if mine!=ref:
    for i,(a,b) in enumerate(zip(mine,ref),1):
        if a!=b: print("first diff at", i, mine[i-6:i], "vs", ref[i-6:i]); break
print("fasta sha256:", hashlib.sha256(ref.encode()).hexdigest())
print("fasta sha256+nl:", hashlib.sha256((ref+"\n").encode()).hexdigest())
print("control-model chain check:")
cseqs={}; cseen=set()
for ln in open(B/"results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/reference_scFv_TREM2_boltz2_prediction.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in cseen: continue
        cseen.add(k); cseqs.setdefault(ln[21],[]).append(AA.get(ln[17:20].strip(),"X"))
for ch in sorted(cseqs):
    s="".join(cseqs[ch]); print(" chain",ch,"len",len(s),"sha256",hashlib.sha256(s.encode()).hexdigest()[:16])
