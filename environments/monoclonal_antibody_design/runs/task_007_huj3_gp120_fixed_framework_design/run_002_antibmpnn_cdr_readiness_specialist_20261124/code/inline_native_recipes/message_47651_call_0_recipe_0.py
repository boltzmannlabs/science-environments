p = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/research/DISPATCH_INSTRUCTION_v2.md"
txt = open(p).read()
i = txt.find("## RESEARCH_GOAL (verbatim)")
print(txt[i:i+4000])
