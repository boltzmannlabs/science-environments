from sci_tools import terminal
import glob
envs=glob.glob('/home/boltzmann10/anaconda3/envs/*/bin/python')
print('n envs',len(envs))
for py in envs:
    o=terminal(f'{py} -c "import peptides,sys; print(sys.executable)" 2>&1 | tail -1')
    if 'Error' not in o['output'] and 'Traceback' not in o['output']:
        print('FOUND peptides:',py,'=>',o['output'].strip())
