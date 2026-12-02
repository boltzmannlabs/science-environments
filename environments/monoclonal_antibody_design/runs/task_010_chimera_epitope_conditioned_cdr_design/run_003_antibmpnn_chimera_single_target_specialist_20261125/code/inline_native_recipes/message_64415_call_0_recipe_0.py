from sci_tools import terminal
import hashlib, os
paths={
 "task":("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md","2cd87a2eb38897f04f6c2cfbaf63b2a5ac203d821fd5c675a465f3698502ff55",4557),
 "benchmark":("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md","24ba0b64965cc1d16f85f9e96c1a7da8f6afbc0b50eb1974eada965aa817e929",1675),
 "case":("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/case.json","319a04525d05e9590a01acc751b7794b12829b6c1b335aa809ba6658e0dfb57b",1158),
}
for k,(p,h,b) in paths.items():
    cur=hashlib.sha256(open(p,'rb').read()).hexdigest()
    sz=os.path.getsize(p)
    print(k,"hash_match",cur==h,"size_match",sz==b,"actual_size",sz,"actual_sha",cur[:16])
