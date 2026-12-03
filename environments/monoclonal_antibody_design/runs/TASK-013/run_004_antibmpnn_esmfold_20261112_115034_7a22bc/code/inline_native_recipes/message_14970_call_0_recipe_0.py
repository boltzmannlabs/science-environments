import json
R='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign'
m=json.load(open(f'{R}/metrics.json'))
m['unresolved']=[
 'Best-of-100 AAR for the benchmark run (only 62/67 samples released)',
 'Experimental KD/binder classification (requires wet-lab SPR/BLI)',
 'scRMSD recomputation with ABB2/ABB3/ABB3-LM predictors (not publicly available); ESMFold track now computed locally with the benchmark protocol (see evaluation.scRMSD.esmfold_track)'
]
json.dump(m,open(f'{R}/metrics.json','w'),indent=1)
print('unresolved updated:', m['unresolved'][2][:80])
