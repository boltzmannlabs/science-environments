T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
chains={}
for line in open('inputs/5ngv.pdb'):
    if line.startswith(('ATOM','HETATM')):
        resn=line[17:20].strip()
        if resn not in T2O: continue
        ch=line[21]; key=line[22:27]
        chains.setdefault(ch,{})[key]=resn
for ch in sorted(chains):
    keys=sorted(chains[ch], key=lambda k:(int(k[0:4]), k[4]))
    seq=''.join(T2O[chains[ch][k]] for k in keys)
    nums=[int(k[0:4]) for k in keys]
    print(ch, len(seq), f"resnum {min(nums)}-{max(nums)}", seq)
