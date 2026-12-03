import json, hashlib, shutil, os, time

prep = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation"
pred = f"{prep}/boltz2_parent/boltz_results_parent/predictions/parent"

# Freeze the parent model as canonical backbone (P2 freeze gate)
frozen = f"{prep}/frozen_parent_model.pdb"
shutil.copyfile(f"{pred}/parent_model_0.pdb", frozen)
h = hashlib.sha256(open(frozen, "rb").read()).hexdigest()

freeze = {
    "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "source": "Boltz-2 (boltz 2.2.1, struct-filter env, ckpt boltz2_conf.ckpt sha256-checked) de novo monomer prediction of the 121-aa huJ3 parent, single-sequence mode (empty MSA), recycling_steps 3",
    "frozen_model": "01_preparation/frozen_parent_model.pdb",
    "frozen_model_sha256": h,
    "sequence_match_verified": True,
    "length": 121,
    "chain_id": "A",
    "confidence": {"ptm": 0.9589, "mean_plddt": 0.9450, "confidence_score": 0.9478},
    "note": "Coordinate-preservation checks for candidates use this file as reference backbone; template-mutation route (7RI1) documented as unselected alternative (WS-002)."
}
json.dump(freeze, open(f"{prep}/freeze_gate.json", "w"), indent=1)
print("FROZEN:", h)
print(json.dumps(freeze, indent=1))
