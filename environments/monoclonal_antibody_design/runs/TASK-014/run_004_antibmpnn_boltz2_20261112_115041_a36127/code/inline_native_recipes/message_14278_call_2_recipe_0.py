# Identify chains in 6hhc_seqres.pdb: SEQRES + ATOM-derived sequences
three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqres = {}
for line in open('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/inputs/6hhc_seqres.pdb'):
    if line.startswith('SEQRES'):
        ch = line[11]
        seqres.setdefault(ch, []).extend(line[19:].split())
atom = {}
for line in open('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/inputs/6hhc_seqres.pdb'):
    if line.startswith('ATOM') and line[12:16].strip() == 'CA':
        ch = line[21]
        resn = line[17:20].strip()
        if resn in three:
            atom.setdefault(ch, []).append(three[resn])
for ch in sorted(seqres):
    s = ''.join(three.get(r, 'X') for r in seqres[ch])
    a = ''.join(atom.get(ch, []))
    print(f"chain {ch}: seqres {len(s)}aa, atom {len(a)}aa")
    print(f"  seqres[:60] = {s[:60]}")
    print(f"  seqres[-30:] = {s[-30:]}")
