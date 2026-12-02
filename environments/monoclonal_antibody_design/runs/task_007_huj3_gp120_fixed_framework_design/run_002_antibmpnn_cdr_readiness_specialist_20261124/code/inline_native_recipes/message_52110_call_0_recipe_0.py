# Different approach: find how sibling task (prior task_007 run precedent mentioned by scout) invoked boltz for the huJ3 monomer.
import subprocess
r = subprocess.run("grep -rn 'boltz' /home/boltzmann10/MONOCLONAL_SUBAGENT --include='*.sh' -l 2>/dev/null | head -5", shell=True, capture_output=True, text=True)
print(r.stdout)
# also check how other tasks called boltz predict (fasta format)
r2 = subprocess.run("grep -rn '|protein' /home/boltzmann10/MONOCLONAL_SUBAGENT --include='*.fasta' 2>/dev/null | head -5", shell=True, capture_output=True, text=True)
print(r2.stdout)
r3 = subprocess.run("find /home/boltzmann10/new_agent_scienece_env -name '*.fasta' -path '*task_00[689]*' 2>/dev/null | head; find /home/boltzmann10/new_agent_scienece_env/antibody_design -name '*.fasta' | head -10", shell=True, capture_output=True, text=True)
print(r3.stdout)
