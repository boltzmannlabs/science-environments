from igdesign.data.pdb_parser import PDBParserAnnotator
p=PDBParserAnnotator(verbal_flag=False)
for ch in ('C','B','A'):
    d=p.parse_PDB('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/inputs/5J13.pdb',ch)
    print(ch, len(d['sequence']), ''.join(d['sequence'])[:30])
