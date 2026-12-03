from sci_tools import terminal
import json, hashlib, os, datetime
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Prospective freeze BEFORE any generation/scoring
freeze={
 "task_id":"task_010_chimera_epitope_conditioned_cdr_design",
 "run_id":"single_target_4g6j_20261126T072534Z",
 "frozen_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "frozen_before":"any fresh generation or evaluator scoring",
 "case":"4g6j_H_L_A",
 "common_candidate_budget_K":16,
 "seeds":[42,123,7],
 "generators":[
   {"id":"diffab_codesign","variant":"codesign_single.pt","mask":"source IMGT HCDR3 prepared indices 96-106 (author 105-110,113-117), native length 11","withheld":"native HCDR3 sequence and loop coordinates withheld from generator; held by evaluator only","intrinsic_signal":"DiffAb generation-order index + model-internal sampling score if emitted (no native-reference metric)"}
 ],
 "prospective_ranking_rule":"Primary = generation seed 42, sample index 0 (generation order), fixed here before any scoring. Where a generator-intrinsic score is emitted by the tool, it is recorded and used to order within each seed; generation order breaks ties. NO evaluator metric (AAR/CAAR/RMSD/Fnat/DockQ/epitopeF1) is used prospectively.",
 "independence_test":"Confirm no evaluator/native-reference file is read by the generation script; hash the frozen candidate set before any evaluator invocation; verify prospective top-1 is determined only from recorded generation order/intrinsic signals.",
 "retrospective_separate":"best-of-K over all 16 candidates computed AFTER freeze and reported separately as retrospective; never labeled prospective.",
 "native_control":"native HCDR3 reconstruction through evaluator must give AAR=1, RMSD~0, epitope F1=1 before candidate scoring; retained as control, not a design.",
 "note":"Public disclosure: 4G6J is a published PDB structure and CHIMERA test case; the agent/tool is not blind to public sequence. Native labels are withheld from the generator at run time; this freeze is prospective for THIS run only, not a claim of pre-publication blindness."
}
p=f"{NR}/work/prospective_freeze.json";os.makedirs(os.path.dirname(p),exist_ok=True)
json.dump(freeze,open(p,'w'),indent=2)
print("freeze sha:",sha(p)[:16])
# Freeze HCDR3 native truth separately in evaluator custody (never given to generator)
truth={"case":"4g6j_H_L_A","native_h3":"ARDLRTGPFDY","imgt_indices_heavy":[96,97,98,99,100,101,102,103,104,105,106],"author_positions":[105,106,107,108,109,110,113,114,115,116,117],"length":11,"source":"antigen_research.json antigen.2 + pinned .pt feature","custody":"EVALUATOR ONLY - not read by generation code"}
q=f"{NR}/work/native_truth_evaluator_only.json";json.dump(truth,open(q,'w'),indent=2)
print("truth custody sha:",sha(q)[:16])
