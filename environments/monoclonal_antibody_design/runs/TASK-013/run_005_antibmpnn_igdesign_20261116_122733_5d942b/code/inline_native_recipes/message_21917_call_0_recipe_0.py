# any insertion codes in H/L/B?
for line in open('stage/5i5k_HLB.pdb'):
    if line.startswith('ATOM'):
        ic = line[26]
        if ic != ' ':
            print("insertion code:", line[21], line[22:27], repr(ic))
print("check done")
# REMARK 465 entries for H (context only)
import re
cur = None
for line in open('5i5k.pdb'):
    if line.startswith('REMARK 465') and len(line) > 30:
        parts = line.split()
        if len(parts) >= 5 and parts[2] in ('MET','ALA','GLY','SER','THR','VAL','ILE','LEU','TYR','TRP','PHE','ASP','GLU','ASN','GLN','LYS','ARG','HIS','CYS','PRO','MSE','UNK'):
            if parts[3] == 'H':
                print("missing H:", parts[4])
