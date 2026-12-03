from sci_tools import terminal
import hashlib, os
paths={
 "task":"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md",
 "benchmark":"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md",
 "case":"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/case.json",
 "meta":"/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/metadata/final_summary.csv",
 "split":"/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/splits/epitope_group.json",
 "feat":"/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/complex_features/4g6j_H_L_A.pt",
 "pdb":"/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/structures/4g6j.pdb",
}
exp={"task":"2cd87a2eb38897f04f6c2cfbaf63b2a5ac203d821fd5c675a465f3698502ff55","benchmark":"24ba0b64965cc1d16f85f9e96c1a7da8f6afbc0b50eb1974eada965aa817e929","case":"319a04525d05e9590a01acc751b7794b12829b6c1b335aa809ba6658e0dfb57b","meta":"2d6aaa796da29ac2271bb628c5490458c15cb0f334d7d8b597e31859123f7818","split":"9faddbd5e10d2fbbf691ec67533e175e0f0ea1f2ce7948a5495dcb1cf3d32b10","feat":"29959cecb887ef3c11142bdd2e381790bd226a385e3191330115dac76209c7f9","pdb":"c07166a287eaddfed1cde5870a02ea1b1ab0789aa958a3757eb16938349bbb17"}
for k,p in paths.items():
    if os.path.exists(p):
        h=hashlib.sha256(open(p,'rb').read()).hexdigest()
        print(k,"OK" if h==exp[k] else "MISMATCH",h[:16])
    else: print(k,"MISSING")
r=terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z 2>&1; echo ===; free -m | sed -n '2p'; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader",timeout=30)
print(r["output"][:2000])
