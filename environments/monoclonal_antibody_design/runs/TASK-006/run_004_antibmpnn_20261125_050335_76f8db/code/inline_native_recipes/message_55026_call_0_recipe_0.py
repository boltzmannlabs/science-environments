from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== inspect pilot.xlsx sheets ===";
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import openpyxl
wb=openpyxl.load_workbook('{run}/evaluation/native/humanness/pilot/pilot.xlsx')
for ws in wb.worksheets:
    print('SHEET',ws.title,ws.max_row,ws.max_column)
    for row in ws.iter_rows(min_row=1,max_row=min(ws.max_row,6),values_only=True):
        print(row[:12])
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"][:5000])
