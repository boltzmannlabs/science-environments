from sci_tools import terminal
import hashlib, json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
GEN=f"{RUN}/02_generation"
files={
 "G1":"PLACEHOLDER",
}
g1=f"{GEN}/g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa"
g2=f"{GEN}/g2_cdr3_pmpnn/seqs/frozen_parent_model.fa"
g3=f"{GEN}/g3_cdr3_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa"
for name,p in [("G1",g1),("G2",g2),("G3",g3)]:
    print(name, hashlib.sha256(open(p,'rb').read()).hexdigest())
