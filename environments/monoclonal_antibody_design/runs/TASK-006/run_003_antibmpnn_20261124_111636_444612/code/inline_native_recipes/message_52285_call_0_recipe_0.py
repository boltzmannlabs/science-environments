from pathlib import Path
p = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/code/run_ppiflow_generation.sh")
t = p.read_text()
t = t.replace('run_one nanobody_rsva "$GEN/ag_rsv_7luc_A.pdb" A "A305"           "$OUT_RSA"',
              'run_one nanobody_rsva "$GEN/ag_rsv_7luc_A_relabel_T.pdb" T "T305"           "$OUT_RSA"')
t = t.replace('run_one nanobody_rsvb "$GEN/ag_rsv_7luc_B.pdb" B "B456"           "$OUT_RSB"',
              'run_one nanobody_rsvb "$GEN/ag_rsv_7luc_B_relabel_T.pdb" T "T456"           "$OUT_RSB"')
p.write_text(t)
print("patched")
