with open('/home/boltzmann10/.sci/cache/scratch/tslp_igdesign/igdesign_pdb_antibody.py') as f:
    lines = f.read().split('\n')

# parse_chain (244-272), add_immunoglobulin (272-297), make_ig_from_regions (297-321)
print('\n'.join(lines[244:321]))
