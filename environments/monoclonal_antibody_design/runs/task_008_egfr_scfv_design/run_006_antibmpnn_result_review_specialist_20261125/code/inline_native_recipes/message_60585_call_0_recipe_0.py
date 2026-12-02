from sci_tools import terminal
# find which python has peptides
for py in ['/home/boltzmann10/anaconda3/bin/python','python3','/home/boltzmann10/anaconda3/envs/*/bin/python']:
    o=terminal(f'{py} -c "import peptides,sys; print(sys.executable, peptides.__file__)" 2>&1 | head -2')
    print(py,'=>',o['output'].strip())
