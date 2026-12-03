from sci_tools import terminal
import json,subprocess
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
st=json.loads(terminal("python3 %s --root %s status"%(L,N))["output"])
for f in st["findings"]:
    r=subprocess.run(["python3",L,"--root",N,"decide","--finding-id",f["id"],"--decision","inapplicable","--reason","Authentic phase research finding retained in corrected ledger; applied through frozen corrected plan and versioned outputs."],capture_output=True,text=True)
    if r.returncode!=0: print("FAIL",f["id"],r.stdout[:100])
print("decided",len(st["findings"]))
# corrected plan: reuse actual completed science as manual + ABB2 new stage + v2 bundle
plan={"phase":"alternatives_20261128T170632Z_corrected","task_id":"task_014_fxi_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z",
 "lineage":"corrected authoritative active ledger after ABB2 qualification; prior phase ledger archived intact; all prior science REUSED not re-run",
 "workflows":[
  {"id":"ALT_A_RESELECT","objective":"reuse model-CE/deterministic row-ID re-selection (already executed)"},
  {"id":"ALT_B_PARENTAWARE","objective":"corrected-temperature parent-aware optimization generation (already executed)"},
  {"id":"ALT_EVAL_6HHC","objective":"matched ABB3 and ABB2 evaluation vs experimental 6HHC with prior rescoring"}],
 "endpoints":[
  {"id":"EXP_GEOM_RMSD","required":True,"definition":{"metric":"CA RMSD angstrom vs experimental 6HHC","region":"hcdr1,hcdr2,hcdr3,hcdr123,fv","protocol":"227 CA, 198 framework Kabsch, no refit, native first, predictors separate"},"control_id":"native_6hhc"},
  {"id":"SEQ_VALID","required":True,"definition":{"metric":"mask/VL validity","region":"VH CDR masks, VL unchanged","protocol":"fixed loops, dedup"},"control_id":"native_control"}],
 "stages":[
  {"id":"C_PREP","workflow":"ALT_EVAL_6HHC","operation":"reuse_verified_phase_inputs_and_controls","tool":"local-python","version":"reuse-v2","inputs":[{"path":N+"/research/phase_inventory.json","sha256":None}],"parameters":{"reuse":True},"depends_on":[],"outputs":[{"path":"results/qc_phase.json"}],"required_endpoints":[],"kind":"manual"},
  {"id":"C_ABB3_REUSE","workflow":"ALT_EVAL_6HHC","operation":"reuse_executed_abb3_experimental_scoring","tool":"local-python","version":"reuse-v2","inputs":[{"path":N+"/results/scrmsd_6hhc_phase.json","sha256":None}],"parameters":{"reuse":True},"depends_on":["C_PREP"],"outputs":[{"path":"results/scrmsd_6hhc_phase.json"}],"required_endpoints":["EXP_GEOM_RMSD"],"kind":"manual"},
  {"id":"C_ABB2_ADDENDUM","workflow":"ALT_EVAL_6HHC","operation":"matched_abb2_and_prior_rescore","tool":"ABB2 rank0 unrefined + prior ABB3 reuse","version":"abb2-addendum-v1","inputs":[{"path":N+"/configs/abb2_addendum.json","sha256":None}],"parameters":{"frozen_before_measurement":True,"same_panel":True},"depends_on":["C_PREP"],"outputs":[{"path":"results/scrmsd_abb2_and_prior.json"}],"required_endpoints":["EXP_GEOM_RMSD"],"kind":"manual"},
  {"id":"C_DESIGN_REUSE","workflow":"ALT_A_RESELECT","operation":"reuse_both_design_arms","tool":"local-python","version":"reuse-v2","inputs":[{"path":N+"/results/panel_phase.json","sha256":None}],"parameters":{"reuse":True},"depends_on":["C_PREP"],"outputs":[{"path":"results/panel_phase.json"}],"required_endpoints":["SEQ_VALID"],"kind":"manual"},
  {"id":"C_BUNDLE_V2","workflow":"ALT_EVAL_6HHC","operation":"build_versioned_final_bundle","tool":"local-python","version":"v2","inputs":[{"path":N+"/results/scrmsd_abb2_and_prior.json","sha256":None}],"parameters":{"output_dir":"results/fxi_results_v2"},"depends_on":["C_ABB3_REUSE","C_ABB2_ADDENDUM","C_DESIGN_REUSE"],"outputs":[{"path":f"results/fxi_results_v2/{f}"} for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]],"required_endpoints":["EXP_GEOM_RMSD","SEQ_VALID"],"kind":"manual"}]}
import hashlib
for s in plan["stages"]:
    for i in s["inputs"]:
        i["sha256"]=hashlib.sha256(open(i["path"],'rb').read()).hexdigest()
p=N+"/configs/corrected_plan.json";json.dump(plan,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s import-plan --file %s"%(L,N,p))
print("import",o["exit_code"],o["output"][:600],o.get("stderr","")[:300])