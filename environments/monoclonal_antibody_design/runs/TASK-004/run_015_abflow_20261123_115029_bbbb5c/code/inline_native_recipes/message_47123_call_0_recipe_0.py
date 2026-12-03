# All standard residues in the local file — but chain C is 124 GLY?? No wait: C GLY=124 atoms... 
# The '-' must come from the SERVICE-side numbering: our chain C has IMGT insertion codes (111A etc.).
# AntiBMPNN's parser may collapse/flag insertion-coded residues. OR: the '-' refers to gaps in the
# sequence representation when it renumbers 1..126 (the '-' residues = the writer's unknown-X tokens?).
# Look: chain C residues = 126, all standard names. The service says unsupported residues ['-'].
# Likely the H3 GLY run in the folded output has residue NAMES fine but the '-' appears in its FASTA
# when parsing... Actually check residue 105-117 region names again — all GLY.
# More probable: the SERVICE parse of insertion codes (111A-C,112A-C) produces '-' placeholders.
# Prior successful AntiBMPNN runs (run_003, WF1) used IMGT-numbered input WITH insertions and worked...
# unless those were submitted in a renumbered form. Check WF1 input numbering:
import subprocess
r=subprocess.run(['head','-5','/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/wf1_antibmpnn/antibmpnn_input_5bv7_seq.pdb'],capture_output=True,text=True)
print(r.stdout)
# count residues with icodes in that accepted file
ic=0
for l in open('/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task4_subagent'.replace('task4_subagent','task_004_lcat_reference_fab_cdrh3_reconstruction')+'/runs/wf1_antibmpnn/antibmpnn_input_5bv7_seq.pdb'):
    if l.startswith('ATOM') and l[27]!=' ': ic+=1
print('WF1 accepted input atoms with insertion codes:',ic)
