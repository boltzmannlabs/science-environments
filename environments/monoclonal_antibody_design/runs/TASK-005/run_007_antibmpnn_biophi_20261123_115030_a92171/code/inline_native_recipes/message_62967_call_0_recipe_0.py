import subprocess
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z/run_001_antibmpnn_interface_refinement/results/oasis_humanness.xlsx"
code=f"""
import openpyxl,json
wb=openpyxl.load_workbook('{p}',data_only=True); ws=wb['Overview']
hdr=[c.value for c in ws[1]]
print('HEADERS (17):')
for i,h in enumerate(hdr): print(' ',i,h)
print()
for row in ws.iter_rows(min_row=2,values_only=True):
    print(json.dumps(dict(zip(hdr,row)),default=str))
"""
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","-c",code],capture_output=True,text=True)
print(r.stdout[:9000],r.stderr[:300])