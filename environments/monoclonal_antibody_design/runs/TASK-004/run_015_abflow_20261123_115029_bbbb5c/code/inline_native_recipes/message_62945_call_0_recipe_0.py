import json, glob, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
gate={'stage':'r-s3-identity','verdict':'NEGATIVE','n_folded':32,
 'checks':{'chains_ABC':32,'all_19_H3_CA':32,'sidechains_present':32,'HETATM':0,'geometric_distinctness_median_RMSD':0.569},
 'failure':'ALL 32 candidate folds have collapsed H3 geometry: 7 consecutive CA-CA bonds <2.5 A (4 bonds <1.0 A) per candidate, min 0.07-0.09 A; the injected designed sequences are present with sidechains but the CSP struct-only fold does not produce physically valid loop geometry on the GLY-bridge template.',
 'decision':'exclude all 32 injected folds as candidate-specific structures; do NOT compute structural/interface endpoints on collapsed geometry and present them as valid; WF4-B conditional generation arm TRIGGERED by this recorded failure.'}
json.dump(gate,open(R+'/runs/s8_fullatom_candidates/identity_gate.json','w'),indent=1)
print('gate recorded')
# check prior co-design inputs for WF4-B qualification
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
p=ENV+'/results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction'
for root,d,fs in os.walk(p):
    for f in fs:
        if 'jsonl' in f or 'summary' in f: print(os.path.join(root,f))
