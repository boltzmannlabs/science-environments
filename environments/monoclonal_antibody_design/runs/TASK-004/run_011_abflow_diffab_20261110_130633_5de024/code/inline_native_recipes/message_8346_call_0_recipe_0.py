
from sci_tools import read_file
import os
SCRATCH='/home/boltzmann10/.sci/cache/scratch/lcat_task'
for fn in ['prepare_v3.py','prepare_agcdr.py','extract_sequences.py','map_cdrh3.py',
           'compute_aar.py','compute_antibmpnn_aar.py','compute_caar.py','compute_rmsd.py',
           'developability.py','interface_contacts.py','find_epitope.py','find_epitope2.py']:
    r = read_file(os.path.join(SCRATCH,fn), limit=30)
    print("="*70)
    print("FILE:", fn)
    print("="*70)
    print(r['content'])
    print()
