# AntiBMPNN rejected the fold: chain C contains '-' residues. The CSP writer emits unknown/mask residues as '-'?
# Inspect the fold PDB for non-standard residue names.
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
import collections
resn=collections.Counter()
for l in open(NEW+'/runs/s7_csp/smoke/5bv7.pdb'):
    if l.startswith('ATOM'): resn[(l[21],l[17:20].strip())]+=1
print(resn)
