# Parse PDB ATOM lines directly to extract chain sequences
three2one = {
 'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E',
 'GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F',
 'PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'
}
chains = {}
with open('/home/boltzmann10/.sci/cache/scratch/5I5K.pdb') as f:
    for line in f:
        if line.startswith('ATOM') and 'C ' in line[12:16]:
            # standard PDB: CA atom at columns 12-16 (atom name)
            atom = line[12:16].strip()
            if atom == 'CA':
                chain = line[21]
                resname = line[17:20].strip()
                if resname in three2one:
                    chains.setdefault(chain, []).append(three2one[resname])
for c in sorted(chains):
    print(f"Chain {c}: len {len(chains[c])}")
    print(''.join(chains[c]))
    print()
