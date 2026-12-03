from sci_tools import terminal
import hashlib, os
checks={
 "diffab_repo":"/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab",
 "diffab_ckpt":"/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/trained_models/codesign_single.pt",
 "diffab_env":"/home/boltzmann10/anaconda3/envs/diffab/bin/python",
 "abmpnn_repo":"/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn",
 "abmpnn_w":"/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/antibmpnn_020.pt",
 "abmpnn_env":"/home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python",
 "eval_repo":"/home/boltzmann10/NAGAJYOTHI/audited_benchmarks_20261109/chimera-bench",
}
for k,p in checks.items():
    print(k,"EXISTS" if os.path.exists(p) else "MISSING", p)
r=terminal("ls /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/design_pdb.py /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py 2>&1",timeout=30)
print(r["output"])
