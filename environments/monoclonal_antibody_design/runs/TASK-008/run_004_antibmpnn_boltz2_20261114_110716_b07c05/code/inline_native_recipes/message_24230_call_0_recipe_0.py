import re
# 1) context of '8 distinct seeds' hits
for p in ['results/task_008_egfr_scfv_design/run_002/report.md','results/task_008_egfr_scfv_design/run_002/run.json',
          'src/task_008_egfr_scfv_design/run_002/inputs/execution_records/tool_details.json']:
    for m in re.finditer(r'.{40}8 distinct seeds.{20}',open(p).read()):
        print(p.split('/')[-1],'|',m.group(0).replace('\n',' '))
# 2) correct ID check (24 hex total)
for p in ['results/task_008_egfr_scfv_design/run_002/run.json','benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md',
          'results/task_008_egfr_scfv_design/run_002/report.md','src/task_008_egfr_scfv_design/run_002/logs/execution_summary.md']:
    ids=set(re.findall(r'6afb04[a-f0-9]{18}',open(p).read()))
    print(p.split('/')[-1],'->',ids)
# 3) no wrong 'original/predeclared' numeric-threshold claims outside the provenance note
t=open('results/task_008_egfr_scfv_design/run_002/report.md').read()
for m in re.finditer(r'.{30}predeclared.{50}',t):
    print('report predeclared ctx:',m.group(0).replace('\n',' ')[:100])
