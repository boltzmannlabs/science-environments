from sci_tools import terminal
import json,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
panel=json.load(open(R+"/results/panel.json"))
P=R+"/inputs/submitted_requests/boltz2/"
# verify the hand-typed submission
check="EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRAGPSYYYAFDVWGQGTTVTVSS"
pl=json.load(open(P+"boltz2_t014sub_ig_hcdr3_1shot_s000.json"))
print("typed match:", check==pl["Protein_Sequences"][0])
if check!=pl["Protein_Sequences"][0]:
    print("ACTUAL:",pl["Protein_Sequences"][0])
# emit exact JSON args for remaining payloads
for p in panel[2:]:
    d=json.load(open(P+"boltz2_%s.json"%p["candidate_id"]))
    print("===",p["candidate_id"])
    print(json.dumps(d["Protein_Sequences"]))