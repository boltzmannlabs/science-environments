import hashlib, os, json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
# Plan: 4 manual stages that register the real consolidation of verified accepted results
plan={
 "workflows":[
   {"id":"wf_trem2_consolidated_matched","objective":"Consolidate four completed, echo-verified anti-TREM2 scFv design routes under one matched Boltz2 comparison; preserve the valid negative optimization outcome and emit the six-file trem2_results bundle."}],
 "endpoints":[
   {"id":"boltz2_iptm","required":True,
    "definition":{"metric":"Boltz2 interface pTM (ipTM)","region":"scFv-TREM2 chain pair, matched prepared complex",
                  "protocol":"Native Boltz2 2.2.1 complex prediction; identical TREM2 construct and settings for reference and all candidates; submitted scFv sequence verified against PDB echo before inclusion; 0-1 scale, higher preferred"},
    "control_id":"matched_reference_scfv"},
   {"id":"boltz2_ptm","required":True,
    "definition":{"metric":"Boltz2 pTM","region":"whole complex","protocol":"Same matched job as ipTM; 0-1, higher preferred; reported separately from ipTM","control_id":"matched_reference_scfv"}},
   {"id":"boltz2_complex_plddt","required":True,
    "definition":{"metric":"Boltz2 complex pLDDT","region":"whole complex","protocol":"Same matched job; raw 0-1 scale (NOT ESMFold 0-100); higher preferred","control_id":"matched_reference_scfv"}},
   {"id":"boltz2_complex_pde","required":True,
    "definition":{"metric":"Boltz2 complex PDE","region":"whole complex","protocol":"Same matched job; lower preferred; reported only where the candidate's matched job recorded it","control_id":"matched_reference_scfv"}}],
 "stages":[
   {"id":"S1_verify_inputs","workflow":"wf_trem2_consolidated_matched",
    "operation":"verify reference, construct and CDR mask identity",
    "tool":"task009_stage0 verification + src/inputs hashes","version":"run_005 consolidation v1",
    "inputs":[{"path":"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_009_trem2_scfv_design.md","sha256":sha("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_009_trem2_scfv_design.md")},
              {"path":"src/inputs/ref_scFv.fasta","sha256":sha(ROOT+"/src/inputs/ref_scFv.fasta")},
              {"path":"src/inputs/trem2_construct.fasta","sha256":sha(ROOT+"/src/inputs/trem2_construct.fasta")},
              {"path":"src/inputs/cdr_mask.json","sha256":sha(ROOT+"/src/inputs/cdr_mask.json")}],
    "parameters":{"construct":"TREM2 Q9NZC2 17-142 + His6","scfv":"golden-gecko-stone 245 aa","protected":"framework+linker+Cys"},
    "seed":None,"depends_on":[],"outputs":[],"required_endpoints":[],"kind":"manual"},
   {"id":"S2_collect_verified","workflow":"wf_trem2_consolidated_matched",
    "operation":"collect echo-verified candidate scores and sequences from four accepted runs",
    "tool":"aggregate_trem2_results.py","version":"v1",
    "inputs":[],"parameters":{"runs":["run_001_antibmpnn_matched","run_002_igdesign_local","run_003_agcdr_backbone","run_004_epitope_abgen_local"]},
    "seed":None,"depends_on":["S1_verify_inputs"],"outputs":[],"required_endpoints":[],"kind":"manual"},
   {"id":"S3_matched_benchmark","workflow":"wf_trem2_consolidated_matched",
    "operation":"matched reference-vs-candidate benchmark from accepted Boltz2 jobs",
    "tool":"aggregate_trem2_results.py","version":"v1",
    "inputs":[],"parameters":{"control":{"iptm":0.8987,"ptm":0.9316,"complex_plddt":0.9424,"pde":0.3989},
                               "catalog_context_only":True,"negative_preserved":True},
    "seed":None,"depends_on":["S2_collect_verified"],
    "outputs":[],"required_endpoints":["boltz2_iptm","boltz2_ptm","boltz2_complex_plddt","boltz2_complex_pde"],"kind":"manual"},
   {"id":"S4_emit_bundle","workflow":"wf_trem2_consolidated_matched",
    "operation":"emit trem2_results six-file bundle and README-level report",
    "tool":"aggregate_trem2_results.py","version":"v1",
    "inputs":[],"parameters":{"bundle_dir":"trem2_results"},
    "seed":None,"depends_on":["S3_matched_benchmark"],
    "outputs":[{"path":"trem2_results/designed_sequences.fasta"},
               {"path":"trem2_results/shortlist.csv"},
               {"path":"trem2_results/metrics.json"},
               {"path":"trem2_results/benchmark_comparison.csv"},
               {"path":"trem2_results/report.md"},
               {"path":"trem2_results/reference_comparison.csv"}],
    "required_endpoints":[],"kind":"manual"}
 ]}
os.makedirs(ROOT+"/execution",exist_ok=True)
json.dump(plan,open(ROOT+"/execution/plan.json","w"),indent=1)
print("plan written; sha",sha(ROOT+"/execution/plan.json"))
