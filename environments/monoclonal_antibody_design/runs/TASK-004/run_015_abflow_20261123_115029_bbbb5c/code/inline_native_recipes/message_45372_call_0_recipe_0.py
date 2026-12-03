# Persist result/next-stage state, then decide the compatible non-excluded route.
# Options analysis given constraints:
# - WF-B lane terminal (no H3 generated) -> s3-realize stays blocked (correct)
# - WF-C route a needs an H3-bearing frozen pool -> none exists
# - WF-C route b: single-fold CSP lane (complex_structure_prediction.ckpt) on... a candidate H3 that doesn't exist
# - The verified NON-NATIVE gly-bridge v6 (597fe83c) IS an H3-bearing masked antibody: leakage-free synthetic bridge, qualified
#   -> user instruction: "A leakage-free synthetic bridge route or eligible frozen pool must be explicitly qualified against the task"
# Route: use AbFlow LOCAL paratope_centric_design (ckpt already exercised in run_001 = renamed duplicate? NO: run_001 was pose-blind H3 co-design on the SAME masked input -> would be a duplicate)
# Better: WF-C route b as specified: struct_generate.py with complex_structure_prediction.ckpt - single-fold of the bridged complex?
# The workflow scientist defined route b as "single-fold generator lane" - fold the MASKED+bridge antibody-antigen complex,
# producing a predicted complex structure (CSP) - then AntiBMPNN realization on the H3 window of the PREDICTED backbone.
# That is scientifically distinct: AbFlow CSP (structure prediction) was never run on this case; conditioning = leakage-free bridge.
import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
state={
 'persisted_utc':'2026-11-24T10:55:00Z',
 'completed_stages':['s0-reuse-gate','s2-agcdr-terminal-manifest (negative outcome, job receipt retained on s2-agcdr-submit)'],
 'blocked_stages':{'s3-realize':'WF-B negative: no H3 in agcdr_diff outputs'},
 'wf_c_route_decision':{
   'route_a':'UNAVAILABLE: no H3-bearing frozen pool exists (WF-B terminal negative)',
   'route_b_selected':True,
   'route_b_definition':'Single-fold CSP lane: fold the leakage-free synthetic-bridge complex (glybridge v6 antibody 597fe83c + antigen d532ebca, same frame) with AbFlow complex_structure_prediction.ckpt (e079d3cf) via struct_generate.py; then AntiBMPNN H3-window realization on the predicted backbone; freeze; EP1-EP9 evaluation',
   'conditioning_qualification':'glybridge v6 is the independently verified non-native placeholder (poly-GLY, 0 clashes, 12.42 A antigen clearance, framework byte-identical); no native H3 sequence/coordinates used; qualified against task input-isolation contract',
   'diversity_caveat':'single deterministic fold (weaker diversity), disclosed',
   'pep_cache_gate':'REQUIRED pre-run inspection of test.pkl cached X/S for 5bv7 + checkpoint flags (user condition): reference-containing cache only for labeled post-freeze control/eval, never candidate reconstruction'},
 'next_actions':['CSP smoke test under shared GPU lock','pep-cache provenance inspection','struct_generate fold','AntiBMPNN realization','freeze','evaluate','package','review']}
json.dump(state,open(NEW+'/runs/next_stage_state.json','w'),indent=1)
print('state persisted')
