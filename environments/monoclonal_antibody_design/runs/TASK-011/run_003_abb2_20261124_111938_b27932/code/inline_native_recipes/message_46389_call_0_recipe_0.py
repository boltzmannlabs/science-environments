# Verify CSV VH matches 6PPG H VH prefix and CSV VL matches L prefix; record CDR masks
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def chainseq(ch):
    res=[];seen=set()
    for l in open('inputs/6ppg.pdb'):
        if l.startswith('ATOM') and l[21]==ch:
            r=l[17:20].strip()
            if r in T2O:
                k=l[22:27]
                if k not in seen: seen.add(k); res.append(r)
    return ''.join(T2O[r] for r in res)
H=chainseq('H'); L=chainseq('L')
vh="EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSGINWSSGGIGYADSVKGRFTISRDNAKNSLYLQMNSLRAEDTALYYCARDIGGFGEFYWNFGLWGRGTLVTVSS"
vl="EIVLTQSPATLSLSPGERATLSCRASQSVRSYLAWYQQKPGQAPRLLIYDASNRATGIPARFSGSGSGTDFTLTISSLEPEDFAVYYCQQRSNWPPATFGGGTKVEIK"
print("VH exact prefix:", H[:len(vh)]==vh, "| VL exact prefix:", L[:len(vl)]==vl)
print("VH len in pdb:", len(H), "VL:", len(L))
import json
json.dump({"hcdr3_only":{"heavy":[96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111]},
           "hcdr123":{"hcdr1":[25,26,27,28,29,30,31,32],"hcdr2":[50,51,52,53,54,55,56,57],"hcdr3":[96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111]},
           "numbering":"0-based sequential on 6PPG chain H (1-based 26-33, 51-58, 97-112)"},
          open('inputs/masks.json','w'), indent=1)
print("masks.json written")
