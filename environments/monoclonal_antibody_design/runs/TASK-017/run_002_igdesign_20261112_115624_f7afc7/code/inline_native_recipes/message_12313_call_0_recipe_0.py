from sci_tools import read_file
for path, off, lim in [
    ("/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/protein_mpnn.py", 255, 75),
    ("/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/features/feature_utils.py", 430, 40),
]:
    r = read_file(path, offset=off, limit=lim)
    print(f"===== {path} [{off}..{off+lim}] =====")
    print(r["content"])
