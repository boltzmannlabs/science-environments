from sci_tools import read_file
r = read_file("/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/contract_sources/legacy-v1/modules/protein-antibody-generation.md", limit=2000)
print(r["content"])
print("TOTAL:", r["total_lines"])
