from sci_tools import terminal
import json,hashlib,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
N=R+"/alternatives_20261128T170632Z"
files={
 "task":"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign.md",
 "benchmark":"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/reference.md",
 "phase_packet":"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/phase_packet.json",
 "research_intake":"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/research_intake.md",
 "prior_manifest":"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/prior-bundle-manifest.json",
 "prior_metrics":R+"/fxi_results/metrics.json",
 "prior_report":R+"/fxi_results/report.md",
 "prior_shortlist":R+"/fxi_results/shortlist.csv",
 "aar":R+"/results/aar_metrics.json",
 "panel":R+"/results/panel.json",
 "scrmsd":R+"/results/scrmsd_abb3_local.json",
 "g1":R+"/execution/G1_freeze_abb3_local.json",
 "boltz_ids":R+"/inputs/execution_records/boltz2_doc_ids.json",
 "fv_pdb":R+"/inputs/fv_osocimab.pdb",
 "seqres_pdb":R+"/inputs/6hhc_seqres.pdb"}
inv={"phase":"alternatives_20261128T170632Z","task_id":"task_014_fxi_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z",
     "files":{k:{"path":v,"sha256":hashlib.sha256(open(v,'rb').read()).hexdigest(),"bytes":os.path.getsize(v)} for k,v in files.items()}}
p=N+"/research/phase_inventory.json"; json.dump(inv,open(p,"w"),indent=1)
print("inventory",p,hashlib.sha256(open(p,'rb').read()).hexdigest())
print(json.dumps(inv["files"],indent=1)[:2500])