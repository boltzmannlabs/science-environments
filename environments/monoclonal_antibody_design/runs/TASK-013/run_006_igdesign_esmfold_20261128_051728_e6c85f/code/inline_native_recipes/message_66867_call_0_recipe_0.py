from sci_tools import terminal
P="/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/data/datasets/pdb_antibody.py"
print(terminal(f"grep -n 'ag_crop\|crop\|epitope\|def __init__' {P} | head -60")["output"])
