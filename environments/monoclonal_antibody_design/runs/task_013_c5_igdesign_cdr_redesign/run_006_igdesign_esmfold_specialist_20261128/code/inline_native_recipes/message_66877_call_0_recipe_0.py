from sci_tools import terminal
P="/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/data/datasets/pdb_antibody.py"
print(terminal(f"sed -n '40,100p;200,235p' {P}")["output"])
