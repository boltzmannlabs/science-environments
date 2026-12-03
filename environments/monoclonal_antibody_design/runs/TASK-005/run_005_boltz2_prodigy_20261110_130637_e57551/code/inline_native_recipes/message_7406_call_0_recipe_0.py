
from collections import defaultdict
chains = defaultdict(lambda: defaultdict(int))
with open('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/evidence/reference/task005_ref_bdbv43.pdb') as f:
    for line in f:
        if line.startswith('ATOM'):
            ch = line[21]
            resseq = int(line[22:26])
            chains[ch][resseq] += 1
for ch in sorted(chains):
    rs = sorted(chains[ch])
    print(f"Chain {ch}: {len(rs)} residues, range {rs[0]}-{rs[-1]}")
