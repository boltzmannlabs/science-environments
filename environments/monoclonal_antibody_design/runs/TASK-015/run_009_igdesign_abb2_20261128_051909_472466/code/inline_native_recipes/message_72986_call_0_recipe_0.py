import shutil
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
s=open(PHASE+'/src/code/eval_abb2_scrmsd.py').read()
s=s.replace("ABB2 (ImmuneBuilder rank-0 unrefined)","ABB3 (ABodyBuilder3 onehot, plddt-loss checkpoint)")
s=s.replace("structs = ROOT/'raw/structures/abb2'","structs = ROOT/'raw/structures/abb3'")
s=s.replace("abb2_scrmsd.json","abb3_alt_scrmsd.json")
s=s.replace("'predictor':'ABB2", "'predictor':'ABB3")
# native band for ABB3 from published row: perCDR 0.50/Fv 0.30 (same pre-frozen band, declared for ABB3 too)
open(PHASE+'/src/code/eval_abb3_scrmsd.py','w').write(s)
print('ABB3 scorer written (same protocol/native band)')
