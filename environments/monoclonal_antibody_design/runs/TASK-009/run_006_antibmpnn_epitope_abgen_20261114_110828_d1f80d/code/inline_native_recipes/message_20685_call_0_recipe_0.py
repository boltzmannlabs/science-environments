import os
spec = open("/home/boltzmann10/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_009_trem2_scfv_design.md").read()
i = spec.find("Expected Output")
print(spec[i:i+1200])
# benchmark reference file
bp = "/home/boltzmann10/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_009_trem2_scfv_design/reference.md"
print("\nbenchmark reference exists:", os.path.exists(bp))
if os.path.exists(bp):
    print(open(bp).read()[:2000])
