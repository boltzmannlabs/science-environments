import glob
# locate the actual prior antibmpnn input
for pat in ['/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_004*/runs/wf1*/*.pdb',
            '/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004*/runs/wf3_antibmpnn/*.pdb']:
    for f in glob.glob(pat)[:4]: print(f)
