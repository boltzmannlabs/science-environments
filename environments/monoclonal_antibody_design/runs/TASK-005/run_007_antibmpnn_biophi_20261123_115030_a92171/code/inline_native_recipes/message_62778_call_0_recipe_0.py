from pathlib import Path
import openpyxl, subprocess
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/evaluation/native/humanness/oasis_full.xlsx"
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","-c",f"import openpyxl;wb=openpyxl.load_workbook('{p}');print('sheets',[w.title for w in wb.worksheets]);[print('--',w.title,w.max_row,w.max_column,[c.value for c in w[1]][:8]) for w in wb.worksheets]"],capture_output=True,text=True)
print(r.stdout[:2000],r.stderr[:500])
# inspect fasta header format from Task006
fa=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/evaluation/native/humanness/all_candidates.fa")
print("\nTask006 FASTA headers:")
for line in fa.read_text().splitlines():
    if line.startswith('>'): print(" ",line[:160])
