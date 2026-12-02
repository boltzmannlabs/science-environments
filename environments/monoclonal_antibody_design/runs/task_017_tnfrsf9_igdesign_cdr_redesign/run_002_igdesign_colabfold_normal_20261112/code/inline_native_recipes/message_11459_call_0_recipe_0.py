from sci_tools import read_file, terminal
# Find the dataset module
out = terminal("find /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src -name '*.py' | head -40")
print(out["output"])
