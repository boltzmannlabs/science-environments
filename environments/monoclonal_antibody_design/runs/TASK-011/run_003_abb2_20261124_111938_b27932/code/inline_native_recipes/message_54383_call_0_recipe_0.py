R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
import csv
rows=list(csv.DictReader(open(R+'/results/benchmark_comparison.csv')))
print('rows',len(rows)); print('cols',list(rows[0]))
for r in rows[:5]: print({k:r[k][:40] for k in list(r)[:8]})
