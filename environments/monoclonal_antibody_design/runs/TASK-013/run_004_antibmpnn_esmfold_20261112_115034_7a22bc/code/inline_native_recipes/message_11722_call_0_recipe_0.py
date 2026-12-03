# Extract VH/VL sequences with PDB residue numbers from 5I5K
three2one = {
 'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E',
 'GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F',
 'PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'
}

# Get chain H (heavy) and L (light) sequences with residue numbers
chains = {}
with open('/home/boltzmann10/.sci/cache/scratch/5I5K.pdb') as f:
    for line in f:
        if line.startswith('ATOM'):
            atom = line[12:16].strip()
            if atom == 'CA':
                chain = line[21]
                resname = line[17:20].strip()
                resnum = line[22:26].strip()
                if resname in three2one and chain in ('H','L','A'):
                    if chain not in chains:
                        chains[chain] = []
                    # Only add if it's the next residue in sequence
                    if not chains[chain] or int(resnum) != chains[chain][-1][0]:
                        chains[chain].append((int(resnum), three2one[resname]))

# Find CDR positions in VH (chain H)
vh = chains['H']
vh_seq = ''.join(aa for _, aa in vh)
vh_resnums = [rn for rn, _ in vh]

# CDR sequences from CSV
hcd1 = 'GYIFSNYW'
hcd2 = 'ILPGSGST'
hcd3 = 'ARYFFGSSPNWYFDV'

for cdr_name, cdr_seq in [('HCDR1', hcd1), ('HCDR2', hcd2), ('HCDR3', hcd3)]:
    idx = vh_seq.find(cdr_seq)
    if idx >= 0:
        start_res = vh_resnums[idx]
        end_res = vh_resnums[idx + len(cdr_seq) - 1]
        print(f"{cdr_name}: positions {start_res}-{end_res} in VH (residue numbers)")
    else:
        print(f"{cdr_name}: NOT FOUND in VH sequence")
        # Try partial match
        for i in range(len(cdr_seq) - 2):
            partial = cdr_seq[i:]
            idx2 = vh_seq.find(partial)
            if idx2 >= 0:
                print(f"  Partial match from position {i+1}: {partial} at VH pos {vh_resnums[idx2]}")
                break

print(f"\nVH total length: {len(vh)} residues")
print(f"VH first residue: {vh_resnums[0]}, last: {vh_resnums[-1]}")
print(f"VL total length: {len(chains['L'])} residues")
print(f"C5 (chain A) total length: {len(chains['A'])} residues")
