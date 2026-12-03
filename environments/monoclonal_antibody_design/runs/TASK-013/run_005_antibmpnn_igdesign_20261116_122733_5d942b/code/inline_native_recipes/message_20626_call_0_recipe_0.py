import hashlib
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
# parse 5i5k
chains = {}
for line in open('/home/boltzmann10/.sci/cache/scratch/task013_new/5i5k.pdb'):
    if line.startswith(('ATOM','HETATM')):
        ch = line[21]; resn = line[17:20].strip(); resseq = line[22:27].strip()
        key = (ch, resseq)
        chains.setdefault(ch, {})
        chains[ch].setdefault(key, resn)
seqs = {}
for ch, residues in chains.items():
    keys = sorted(residues.keys(), key=lambda k: (int(''.join(c for c in k[1] if c.isdigit())), k[1]))
    seq = ''.join(three2one.get(residues[k], 'X') for k in keys if residues[k] in three2one)
    seqs[ch] = seq
    nums = [int(''.join(c for c in k[1] if c.isdigit())) for k in keys]
    print(f"chain {ch}: {len(keys)} residues, resSeq {min(nums)}-{max(nums)}, std-aa seq len {len(seq)}")
print()
print("H == REF_VH:", seqs['H'] == REF_VH)
print("L == REF_VL:", seqs['L'] == REF_VL)
print("X == REF_VH:", seqs['X'] == REF_VH)
print("Y == REF_VL:", seqs['Y'] == REF_VL)
# CDR check on H using 1-based positions 26-33, 51-58, 97-111 IF numbering is 1-based contiguous
hkeys = sorted(chains['H'].keys(), key=lambda k: int(''.join(c for c in k[1] if c.isdigit())))
hnum2aa = {int(''.join(c for c in k[1] if c.isdigit())): three2one.get(chains['H'][k],'X') for k in hkeys}
def rng(a,b): return ''.join(hnum2aa.get(i,'?') for i in range(a,b+1))
print("H 26-33:", rng(26,33), "| expect GYIFSNYW")
print("H 51-58:", rng(51,58), "| expect ILPGSGST")
print("H 97-111:", rng(97,111), "| expect ARYFFGSSPNWYFDV")
# contacts: min CA distance H->A and H->B, L->A, L->B
import math
ca = {}
for line in open('/home/boltzmann10/.sci/cache/scratch/task013_new/5i5k.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ch = line[21]; xyz = (float(line[30:38]),float(line[38:46]),float(line[46:54]))
        ca.setdefault(ch, []).append(xyz)
import itertools
for ab in ['A','B']:
    for fab in ['H','L','X','Y']:
        best = min(math.dist(p,q) for p in ca[fab] for q in ca[ab])
        print(f"min CA dist {fab}-{ab}: {best:.2f}")
