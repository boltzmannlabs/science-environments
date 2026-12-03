import subprocess, os, hashlib, json

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
inp = os.path.join(task_dir, "inputs")
os.makedirs(inp, exist_ok=True)

# Fetch 7RI1 polymer entity 1 (authors chain A = gp120) from RCSB
pdb_url = "https://files.rcsb.org/download/7RI1.pdb"
r = subprocess.run(["curl", "-sSL", "--max-time", "120", "-o", os.path.join(inp, "7ri1.pdb"), pdb_url],
                   capture_output=True, text=True)
print("curl rc:", r.returncode, r.stderr[:200])

fp = os.path.join(inp, "7ri1.pdb")
if os.path.exists(fp):
    h = hashlib.sha256(open(fp, "rb").read()).hexdigest()
    print("7ri1.pdb sha256:", h, "size:", os.path.getsize(fp))
    # header lines
    txt = open(fp).read()
    for ln in txt.splitlines():
        if ln.startswith(("HEADER", "TITLE", "COMPND", "DBREF ")) and len(ln) > 6:
            print(ln[:100])
