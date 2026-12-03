import json
d = json.load(open('results/task_009_trem2_scfv_design/run_002_igdesign_local/raw/v3_metrics_and_echo.json'))
print(json.dumps(d)[:500])
