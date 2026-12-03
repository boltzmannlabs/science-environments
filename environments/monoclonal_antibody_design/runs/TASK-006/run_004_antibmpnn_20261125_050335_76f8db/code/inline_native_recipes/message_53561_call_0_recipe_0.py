from sci_tools import terminal
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
run = f"{root}/run_001_ppiflow_antibmpnn_boltz2"
# Verify all required input artifacts exist for stage declarations
import hashlib, os
paths = [
    f"{run}/shared/prep/scaffold_3eakA.pdb",
    f"{run}/shared/prep/position_map.json",
    f"{run}/shared/prep/parent_cdr_lengths.json",
    f"{run}/shared/prep/prep_declarations.json",
    f"{run}/shared/prep/ag_ha_5vli_AB.pdb",
    f"{run}/shared/prep/ag_rsv_7luc_ABC.pdb",
    f"{run}/wfA/generation_inputs/framework_3eakA_nocdr.pdb",
    f"{run}/wfA/generation_inputs/ag_ha_5vli_B.pdb",
    f"{run}/wfA/generation_inputs/ag_rsv_7luc_A.pdb",
    f"{run}/wfA/generation_inputs/ag_rsv_7luc_B.pdb",
    f"{run}/wfA/generation/HA/sample_metrics.csv",
    f"{run}/wfA/generation/RSV_A/nanobody_rsva_9.pdb",
    f"{run}/wfB/antibmpnn_platform/extracted/antibmpnn_results.csv",
    f"{run}/wfB/antibmpnn_platform/extracted/run_manifest.json",
]
for p in paths:
    ok = os.path.isfile(p)
    h = hashlib.sha256(open(p,'rb').read()).hexdigest() if ok else None
    print(f"{os.path.basename(p):40s} {'OK ' if ok else 'MISS'} {h}")
