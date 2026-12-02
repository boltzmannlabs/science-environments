import importlib.util
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
spec=importlib.util.spec_from_file_location('sd',RUN+'/code/stage_driver.py'); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
print('hcdr123 version',m._active_version('S1_generate_hcdr123'))
print('hcdr3 version',m._active_version('S1_generate_hcdr3'))
