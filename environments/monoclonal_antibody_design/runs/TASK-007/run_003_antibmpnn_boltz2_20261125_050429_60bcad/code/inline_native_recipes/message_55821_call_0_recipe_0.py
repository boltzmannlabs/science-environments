import json
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/generation_manifest.json"
d=json.load(open(p))
d["graphs"]["G1"]["sha256"]="a969b9d670e8f4177b6c66b485b10c05f4e739eb7c5f577bbdac11fd6311b4ac"
d["graphs"]["G2"]["sha256"]="bb40aa2fafc56805671a9b8f5d27a6d1e7436c811db012d26bcc9b95df93e65f"
d["graphs"]["G3"]["sha256"]="62d6d7780ba5be2e8be411654514fe1d78dfa622ccb982a5a3e8c2b07605b464"
open(p,"w").write(json.dumps(d,indent=1)+"\n")
print("manifest hashes set")
