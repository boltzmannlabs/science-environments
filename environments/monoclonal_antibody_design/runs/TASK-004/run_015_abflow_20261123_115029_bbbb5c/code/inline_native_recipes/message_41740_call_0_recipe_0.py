import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/research/'
ws=json.load(open(R+'antibody_workflow_scientist_v2.research.json'))
for fid in ['workflow/shared-skeleton-S0-S4','workflow/epitope-residues-nonleaking-derivation','workflow/max-tokens-budget-risk','workflow/antibmpnn-window-adapter','workflow/controls-package','workflow/main-open-decisions','workflow/next-run-id-recommendation','workflow/distinctness-map-and-portfolio-size']:
    f=[x for x in ws['findings'] if x['finding_id']==fid][0]
    print('####', fid)
    print((f.get('claim') or '')[:2200])
    print()
