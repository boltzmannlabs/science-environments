import math
for line in open('5ggs.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21] in 'ZA' and line[17:20].strip() in ('ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL'):
        if line[21]=='Z' and int(line[22:26])==63:
            print('Z63:', line[30:54])
