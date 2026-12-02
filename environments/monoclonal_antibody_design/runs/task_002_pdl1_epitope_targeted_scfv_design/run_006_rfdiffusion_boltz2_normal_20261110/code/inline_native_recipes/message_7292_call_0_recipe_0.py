from sci_tools import terminal, search_files
import json

# Find all config files in the repo
r = terminal("find /home/boltzmann10/.sci/cache/scratch/germinal_repo/configs -type f | sort")
print(r["output"])
# Inspect PDB file structure
r2 = terminal("head -30 /home/boltzmann10/.sci/cache/scratch/germinal_repo/pdbs/scfv.pdb; echo ---; wc -l /home/boltzmann10/.sci/cache/scratch/germinal_repo/pdbs/*.pdb")
print(r2["output"][:3000])
