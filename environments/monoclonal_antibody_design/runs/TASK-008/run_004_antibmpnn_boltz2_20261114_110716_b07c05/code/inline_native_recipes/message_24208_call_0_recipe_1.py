p='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md'
t=open(p).read()
t=t.replace('''  a same-method local replica (identical inputs and
  parameters) completed 2026-11-16 but 0/4 samples passed the predeclared geometry gates
  (CDR-internal chain breaks), so zero candidates entered evaluation; evidence archived in
  its run.json/report.md.''','''  same-method local replicas completed 2026-11-16
  (v1 partial-context, superseded; v2 with complete 226-antibody conditioning asserted
  pre+post generation) and 0/8 samples passed the predeclared geometry gates
  (CDR-internal chain breaks up to 10.9 A), so zero candidates entered evaluation; evidence
  archived in its run.json/report.md.''')
open(p,'w').write(t)
print('comparison.md updated')
