# The designed FASTA (215) covers ALL chains concatenated? No — it starts EVQLQQSGA... = heavy. But length 215 vs chain 199.
# parse_PDB dedups by (num,icode)? Insertion codes in 2q8b? Check raw counts:
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
n=0; seen=set()
icodes=set()
for line in open(R+'/inputs_external/chimera_data/structures/2q8b.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]=='H':
        icodes.add(line[26].strip())
        key=(int(line[22:26]),line[26].strip())
        if key not in seen: seen.add(key); n+=1
print('H CA residues (with icode):', n, 'icodes:', icodes)
# protein_mpnn parse_PDB: check its dedup
import subprocess
src=open('/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/protein_mpnn_utils.py').read()
i=src.find('def parse_PDB(')
print(src[i:i+1800])
