p='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md'
t=open(p).read()
t=t.replace('- run_002 (Boltzmann lane, waiting_remote): no comparable output yet — regeneration pending\n  (epitope_abgen 6afb04eb9850a93adf684c8f); status documented in its run.json/report.md.',
 '- run_002 (Boltzmann lane, waiting_remote): no comparable output — remote epitope_abgen\n  6afb04eb9850a93adf684c8f still pending; a same-method local replica (identical inputs and\n  parameters) completed 2026-11-16 but 0/4 samples passed the predeclared geometry gates\n  (CDR-internal chain breaks), so zero candidates entered evaluation; evidence archived in\n  its run.json/report.md.')
open(p,'w').write(t)
print('comparison.md updated')
