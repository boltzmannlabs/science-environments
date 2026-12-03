import json
RUN = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
txt = open(RUN + "/inputs/execution_records/tool_details.json").read()
print("tool_details.json:", txt[:275])
try:
    res = json.load(open(RUN + "/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/raw/reference_control_nodeapi_result.json"))
except Exception as e:
    print("ERR", e)
    import glob
    print(glob.glob("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/raw/*"))
