# Designed chain = FULL pdb chain (215 residues incl. gaps filled?), native heavy_sequence = 199.
# AntiBMPNN outputs per-PDB-chain sequence (215 = parsed chain length). Compare against PDB chain seq instead.
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
SEQ3TO1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq=[]
seen=set()
for line in open(R+'/inputs_external/chimera_data/structures/2q8b.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]=='H':
        num=int(line[22:26])
        if num in seen: continue
        seen.add(num); seq.append(SEQ3TO1.get(line[17:20].strip(),'X'))
pdb_h=''.join(seq)
print('pdb H len', len(pdb_h))
d="EVQLQQSGAXELLRPGASVKLSCIVSGFKIXXXXKDTSMHWVKQRPEQGLEWIGRIDPAXXNDNSEYDPKFQXGKATITADTSSNTAYLQLSSLTSEDSAVYYCTLSXXXXXXXXHFWGQGTTLTVSSAKTTPPSVYPLAPGCSSVTLGCLVKGYFPESVTVTWNSVHTFPALLQSGLYTMSSSVTVPSSTWPSQTVTCSVAHPASSTTVDKKLE"
print('designed len', len(d))
diff=[i for i in range(min(len(pdb_h),len(d))) if pdb_h[i]!=d[i]]
print('n diffs:', len(diff), diff)
