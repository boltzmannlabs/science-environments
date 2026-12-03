from sci_tools import read_file, search_files
# Find how PdbAntibodyDataset extracts sequence + CDR positions
r = search_files("def __getitem__|def __init__|sequence|chain_seq|get_sequence|anarci|IMGT|kabat", path="/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/data/datasets/pdb_antibody.py", limit=40)
print(r["matches_text"][:3000])
