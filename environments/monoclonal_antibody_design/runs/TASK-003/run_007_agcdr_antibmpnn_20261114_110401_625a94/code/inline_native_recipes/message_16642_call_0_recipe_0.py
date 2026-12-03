# find P63 coordinate in emitted PDB and H chain first residue coords
for line in open('inputs/pd1_frk_fv_complex.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ch, r = line[21], int(line[22:26])
        if (ch=='P' and r==63) or (ch=='H' and r==1) or (ch=='H' and r==100):
            print(ch, r, line[30:54])
