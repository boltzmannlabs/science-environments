p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/workflow.md"
s=open(p).read()
s=s.replace("chain A=VH 120 aa / chain B=VL 109 aa","chain A=VH 120 aa / chain B=VL 107 aa (crystal construct ends K107; byte-identical to reference VL)")
open(p,"w").write(s)
print("workflow.md corrected")
