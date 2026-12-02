import json
m = json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/lcat_results/metrics.json'))
g30 = m['candidates']['abflow_g30_seed20261114']
missing_pmets = [c['candidate_id'] for c in g30 if c['pmets'] in (None, '', 0) and c['pmets'] != 0]
print('g30 n =', len(g30), '| pmets missing:', missing_pmets)
print('frozen ranks complete:', sorted(int(c['frozen_rank']) for c in g30) == list(range(1,33)))
print('pools:', list(m['candidates'].keys()))
print('pool stats keys:', list(m['pool_statistics'].keys()))
