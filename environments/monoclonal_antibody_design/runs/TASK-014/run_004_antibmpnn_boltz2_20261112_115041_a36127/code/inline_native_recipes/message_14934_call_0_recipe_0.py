import json, urllib.request

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
jobs = json.load(open(f"{ROOT}/bench_run/complex_jobs.json"))

def read_fasta3(path):
    seqs = []
    for line in open(path):
        if line.startswith(">"):
            seqs.append("")
        else:
            seqs[-1] += line.strip()
    return seqs

D = "/home/boltzmann10/.sci/cache/scratch/fxi_complex_payloads"
results = {}
for name in ("task014_hcdr3_002", "task014_hcdr123_002"):
    seqs = read_fasta3(f"{D}/{name}.fasta")
    # byte-exact vs jobs dict
    assert seqs == jobs[name], f"{name} fasta/jobs mismatch!"
    payload = {"experimentData": {"Protein_Sequences": seqs},
               "job_name": "Boltz2",
               "experimentName": f"{name}_complex3_v2"}
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/submit-job",
                                 data=json.dumps(payload).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        res = json.load(r)
    print(name, "->", json.dumps(res)[:200])
    results[name] = res

json.dump(results, open(f"{ROOT}/bench_run/complex_resubmit_docids.json", "w"), indent=1)