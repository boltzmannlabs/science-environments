from sci_tools import search_files
r = search_files("annotate_chain|import.*annotate|from.*annotate", path="/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/data/datasets/pdb_antibody.py", limit=10)
print(r["matches_text"][:800])
# find the definition
r2 = search_files("def annotate_chain", path="/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign", limit=10)
print(r2["matches_text"][:800])
