from sci_tools import terminal
r = terminal("sed -n '250,265p' /home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/peptides/tables/__init__.py && echo '=== PK ===' && sed -n '1,20p' /home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/peptides/tables/__init__.py && echo '=== SIGN ===' && sed -n '84,90p' /home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/peptides/tables/__init__.py")
print(r["output"])
