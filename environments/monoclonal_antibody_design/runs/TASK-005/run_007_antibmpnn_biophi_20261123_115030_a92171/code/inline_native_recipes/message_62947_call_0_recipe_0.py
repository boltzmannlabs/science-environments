import subprocess
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z/run_001_antibmpnn_interface_refinement/results/oasis_humanness.xlsx"
code=f"""
import openpyxl
wb=openpyxl.load_workbook('{p}',data_only=True)
print('sheets:',[w.title for w in wb.worksheets])
for name in ['Overview','VH','VL']:
    if name in wb.sheetnames:
        ws=wb[name]; print('===',name,ws.max_row,ws.max_column)
        for row in ws.iter_rows(min_row=1,max_row=min(ws.max_row,9),values_only=True):
            print(' ',[str(x)[:22] if x is not None else '' for x in row[:12]])
"""
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","-c",code],capture_output=True,text=True)
print(r.stdout[:8000],r.stderr[:500])