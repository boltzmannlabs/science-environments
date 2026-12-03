# Sanity: framework-only RMSD of native control after fit, and check ordering of residues
# Maybe the issue: my analyzer sorted by residue NUMBER but the model B-factor lines / O atom missing?
import numpy as np
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
BB=['N','CA','C','O']
def parse(path, chains_wanted=None):
    ch={}
    for l in open(path):
        if l.startswith('ATOM'):
            c=l[21]
            if chains_wanted and c not in chains_wanted: continue
            rn=l[22:27]; resn=l[17:20].strip()
            if resn not in T2O: continue
            a=l[12:16].strip()
            if a not in BB: continue
            ch.setdefault(c,{}).setdefault(rn,{'atoms':{}})
            ch[c][rn]['atoms'][a]=(float(l[30:38]),float(l[38:46]),float(l[46:54]))
    return ch
# count O atoms present
nat=parse('results/structures/native_reference.pdb')
ref=parse('inputs/6ppg.pdb', {'H','L'})
nA=nat['A']; nO=sum(1 for r in nA.values() if 'O' in r['atoms'])
print("model chain A: residues", len(nA), "with O:", nO)
rH=ref['H']
rO=sum(1 for r in list(rH.values())[:123] if 'O' in r['atoms'])
print("ref H first 123: with O:", rO)
# check OXT/missing O issues: my matrix assumed exactly 4 atoms/residue
missing=[k for k in list(rH.keys())[:123] if len(rH[k]['atoms'])<4]
print("ref H residues missing backbone atoms:", missing[:10])
missingA=[k for k in nA if len(nA[k]['atoms'])<4]
print("model A residues missing bb:", missingA[:10])
