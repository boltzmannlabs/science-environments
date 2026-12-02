from sci_tools import terminal
# Check the igdesign and mlfold environments as declared in predeclaration
r = terminal("ls /home/boltzmann10/anaconda3/envs/ | grep -i 'igdesign\\|mlfold\\|peptide' && echo '---' && /home/boltzmann10/anaconda3/envs/igdesign/bin/python -c 'import peptides; print(peptides.__version__)' 2>&1")
print(r["output"])
