from pathlib import Path
from openpyxl import load_workbook
D=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/reference')
for p in sorted(D.glob('NIHMS*.xlsx')):
 try:
  wb=load_workbook(p,read_only=True,data_only=True)
  print(p.name,wb.sheetnames)
  for ws in wb.worksheets:
   print(' ',ws.title,ws.max_row,ws.max_column)
 except Exception as e: print(p.name,'ERR',e)
