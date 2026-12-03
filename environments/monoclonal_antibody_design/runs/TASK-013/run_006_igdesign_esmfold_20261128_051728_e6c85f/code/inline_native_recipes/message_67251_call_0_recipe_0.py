import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
d=json.load(open(RUN+"/analysis/candidate_selection.json"))
VH=d["reference_vh"]; VL=d["reference_vl"]
# prior panel used VH-linker-VL; check linker sequence from prior esmfold model construction if recorded
# standard 15-residue (G4S)3 linker
LINKER="GGGGSGGGGSGGGGS"
recs=[{"candidate_id":"native","vh":VH,"vl":VL,"scope":"reference"}]+d["candidates"]
out=[]
for r in recs:
    seq=r["vh"]+LINKER+r["vl"]
    out.append({"candidate_id":r["candidate_id"],"scope":r["scope"],"vh":r["vh"],"vl":r["vl"],"linker":LINKER,"scfv":seq,"length":len(seq)})
json.dump(out,open(RUN+"/analysis/evaluation_panel.json","w"),indent=2)
for r in out: print(r["candidate_id"],r["scope"],"len",r["length"])
print("scfv[120:140] native:",out[0]["scfv"][120:140])
