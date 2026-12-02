import json, hashlib, os
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=f"{E}/src/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
cfg={
 "task_id":"task_005_gal3bp_glycan_aware_interface_refinement",
 "run_id":"run_002_igdesign_codesign",
 "workflow_id":"igdesign_lm_codesign",
 "status":"in_flight",
 "lineage":{"parent_run":"gal3bp_results (AntiBMPNN fixed-backbone, completed_with_caveats)","relationship":"parallel distinct strategy; consumes run's W1 reference complex read-only","historical_components":[]},
 "task_requirements":{
   "objective":"glycan-aware interface refinement of BDBV-43-derived candidates on Gal-3BP E1-window; second design engine (antigen-conditioned LM codesign) beyond fixed-backbone AntiBMPNN",
   "constraints":["preserve chain pairing VH/VL and framework outside declared CDR mask","matched evaluation conditions vs reference and vs run gal3bp_results candidates","Mut1 stays published control","study-specific numbers stay NEEDS_INPUT/not_comparable"],
   "metrics":["designed/unique/shortlisted counts","per-sample CE loss (design confidence)","matched AFM iptm per rank","interface chemistry (contacts/H-bonds/salt)","Prodigy dG","glycan dSASA (N344 window)","persistence across 5 ranks"]},
 "input_inventory":[
   {"path":"inputs/igdesign_input_complex.pdb","provenance":"run gal3bp_results W1 AFM rank_001 (doc 6af879cf9de6b44b075d7f4c) + 3-letter SEQRES added","sha256":sha(f"{R}/inputs/igdesign_input_complex.pdb"),"validation":"igdesign PDBParserAnnotator parse OK; chains A 122 / B 106 / C 567; A byte==reference VH"},
   {"path":"inputs/hcdr123_gal3bp.yaml","provenance":"this run","sha256":sha(f"{R}/inputs/hcdr123_gal3bp.yaml"),"validation":"positions 0-based verified vs igdesign annotate_chain on full VH (no truncation)"},
   {"path":"inputs/igdesign_cdr_positions.json","provenance":"igdesign structure_analysis.annotate_chain","sha256":sha(f"{R}/inputs/igdesign_cdr_positions.json")},
   {"path":"inputs/ref_sequences.fasta","provenance":"PDB 7KEW BDBV-43 Fv","sha256":sha(f"{R}/inputs/ref_sequences.fasta")},
   {"path":"code/run_igdesign_mmap.py","provenance":"copied from task_017 validated wrapper (skill igdesign-memory-safe-inference)","sha256":sha(f"{R}/code/run_igdesign_mmap.py")}],
 "workflow_plan":{
   "designed_strategies":4,"selected":2,
   "planning_table":[
     {"run_id":"gal3bp_results","strategy":"fixed-backbone AntiBMPNN both-chain CDR redesign + matched AFM eval","status":"completed_with_caveats"},
     {"run_id":"run_002_igdesign_codesign","strategy":"antigen-conditioned LMDesign heavy-CDR123 codesign + matched AFM eval","status":"selected, executing"},
     {"run_id":"run_003_epitope_abgen_backbone","strategy":"epitope-conditioned backbone+sequence regeneration (platform epitope_abgen)","status":"blocked: 3 independent jobs 404-forever (docs in task env history 2026-11-14); server-side hang class; lane superseded by local generators"},
     {"run_id":"run_004_agcdr_backbone","strategy":"local AgCDR-diff CDR backbone regeneration + AntiBMPNN sequencing","status":"blocked: finetuned checkpoint missing (/home/boltzmann10/gpu_job/checkpoints/interface_geometry/20260916_184746/best.pt absent); repo comparison scripts crash on dataset API mismatch"}],
   "stages":[
     {"stage_id":"G1_generation","purpose":"100-sample IgDesign codesign","status":"in_flight","tool_calls":[
        {"call_id":"run002-igdesign-gen","tool":"IgDesign (LMDesign+igMPNN) local","actual_identifier":"commit 70431eef0afaf0496d7d84e22dfdc1980ec9e70, ckpts igdesign_acvr2b_holdout + igmpnn_acvr2b_holdout","source":"open_source","purpose":"antigen-conditioned heavy CDR123 sequence codesign","selection_reason":"second independent design engine; Boltzmann has no LM codesign tool; ToolUniverse none","status":"in_flight","inputs":"inputs/hcdr123_gal3bp.yaml","parameters":{"samples":100,"seed":0,"temperature_pmpnn":0.5,"temperature_lm":0.5,"scope":"heavy CDR1/2/3, VL fixed, antigen-conditioned, fp16"},"parameter_descriptions":{"samples":"10 decoding orders x 10 PMNN x 1 LM","fp16":"memory-forced operating point (skill recipe), documented not equivalent to fp32"},"resources":{"gpu":"RTX 3090 24GB","peak_expected":"~17.5 GB"},"execution":{"env":"/home/boltzmann10/anaconda3/envs/igdesign","cmd":"python code/run_igdesign_mmap.py inputs/hcdr123_gal3bp.yaml"},"outputs":"pending","validation":"pending","fallback":None}]},
     {"stage_id":"G2_gates","purpose":"dedupe, mask containment, framework identity, liabilities","status":"pending","tool_calls":[]},
     {"stage_id":"G3_matched_eval","purpose":"top-3 AFM evaluation matched to gal3bp_results W3 protocol","status":"pending","tool_calls":[]},
     {"stage_id":"G4_chemistry","purpose":"interface chemistry, Prodigy, glycan dSASA, persistence","status":"pending","tool_calls":[]},
     {"stage_id":"G5_packaging","purpose":"results bundle + benchmark comparison rows","status":"pending","tool_calls":[]}]},
 "artifact_links":{"workflow_md":"src/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/workflow.md"},
 "completion_summary":{"counts":{"designed_strategies":4,"executed":1,"executing":1,"blocked":2},"remaining_requirements":["generation+gates+eval","shortlist+report"],"last_update":"2026-11-15T09:05:00Z"}
}
os.makedirs(f"{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement",exist_ok=True)
json.dump(cfg,open(f"{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign.json","w"),indent=1)
h=sha(f"{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign.json")[:16]
open(f"{R}/run.yaml","w").write(f"task_id: task_005_gal3bp_glycan_aware_interface_refinement\nrun_id: run_002_igdesign_codesign\nconfig: configs/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign.json\nconfig_sha256_16: {h}\nstatus: in_flight\n")
open(f"{R}/logs/agent_scientist_log.md","w").write(f"# agent_scientist_log.md — run_002_igdesign_codesign\n\n- [2026-11-15 ~09:00Z] Multi-workflow expansion for task_005 authorized by user. Designed 4 strategies (2 executable now, 2 blocked with evidence). run_002 selected: IgDesign antigen-conditioned heavy-CDR123 codesign. Input prepared: reference complex + 3-letter SEQRES (parser requires Proper-case 3-letter codes; 1-letter SEQRES fails three2one). Positions verified 0-based on full untruncated VH via dataset preflight. fp16 wrapper copied from task_017. Config written before submission; run.yaml hash {h}.\n")
open(f"{R}/logs/execution_summary.md","w").write("# execution_summary.md — run_002_igdesign_codesign\n\n## Stages\n\n| # | Stage | Tool | Status |\n|---|---|---|---|\n| G1 | Generation (100 samples) | local IgDesign fp16 | in flight |\n| G2 | Gates | local | pending |\n| G3 | Matched AFM eval top-3 | Boltzmann Multimer | pending |\n| G4 | Chemistry/Prodigy/glycan/persistence | local | pending |\n| G5 | Packaging | local | pending |\n\n## Counts\n\nGenerated: 0 (job starting). \n\nLinks: [workflow.md](../workflow.md) | [activity log](agent_scientist_log.md) | [config](../../../../configs/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign.json)\n")
print("config + run.yaml + logs written; hash", h)