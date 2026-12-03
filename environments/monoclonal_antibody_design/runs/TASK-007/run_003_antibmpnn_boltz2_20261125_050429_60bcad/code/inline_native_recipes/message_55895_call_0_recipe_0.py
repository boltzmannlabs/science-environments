import hashlib, json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
RUN=ROOT/"run_001_huj3_cdr_fixed_framework_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rel(p): return str(Path(p).relative_to(ROOT))
def art(p): return {"path":rel(p),"sha256":sha(p)}

# Ledger-expected (no run prefix) paths -> actual verified FASTA
mapping={
 "02_generation/g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa":
   RUN/"02_generation/g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa",
 "02_generation/g2_cdr3_pmpnn/seqs/frozen_parent_model.fa":
   RUN/"02_generation/g2_cdr3_pmpnn/seqs/frozen_parent_model.fa",
 "02_generation/g3_cdr3_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa":
   RUN/"02_generation/g3_cdr3_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa",
}
for link, target in mapping.items():
    lp=ROOT/link
    lp.parent.mkdir(parents=True, exist_ok=True)
    if not lp.exists():
        lp.symlink_to(target)
    print(link, "->", "OK" if sha(lp)==sha(target) else "HASH MISMATCH")

EV=ROOT/"execution_evidence"
e2={"outcome":"success","summary":"Three generation graphs executed on frozen backbone under shared GPU lock: G1 CDR1 via AntiBMPNN, G2 CDR3 mask via vanilla ProteinMPNN, G3 CDR3 mask via AntiBMPNN. 1000 samples each at temp 0.1, seed 37, backbone noise 0. Launch-path/jsonl format defects repaired without changing scientific settings. Ledger-expected paths are symlinks to the verified run_001 artifacts (identical bytes).","artifacts":[art(ROOT/l) for l in mapping]}
(EV/"S2_generate_evidence.json").write_text(json.dumps(e2,indent=1)+"\n")
print("S2 evidence updated")
