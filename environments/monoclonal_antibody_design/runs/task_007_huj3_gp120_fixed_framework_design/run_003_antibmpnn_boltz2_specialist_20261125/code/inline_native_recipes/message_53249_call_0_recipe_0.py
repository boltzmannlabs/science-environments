from sci_tools import terminal
# Check the ProteinMPNN run script arguments
r = terminal("grep -n 'add_argument' /home/boltzmann10/feb_work/ProteinMPNN/protein_mpnn_run.py")
print(r["output"][:5000])
