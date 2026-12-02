#!/usr/bin/env python
"""E2 gate P1: pilot — Protenix rebuild of reference + 2 W1 candidates on D0-a construct.
Chain IDs H/L/A, seed 37, one complex per inference. Records wall time + GPU readings.
Scores pilot complexes with Prodigy. Writes evaluation/logs/pilot_report.json.
"""
import json, os, subprocess, sys, time, shutil, glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e2_common as C

PROTENIX = "/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix"
OUT = os.path.join(C.EVAL, "pilot")
RAW = os.path.join(C.EVAL, "raw")
LOGS = os.path.join(C.EVAL, "logs")
JIN = os.path.join(C.EVAL, "json_inputs")
for d in (OUT, RAW, LOGS, JIN):
    os.makedirs(d, exist_ok=True)

REF = C.load_reference()
W1 = C.load_w1()
AG = C.get_antigen_seq()

PILOT_IDS = ["reference", "T001-W1-C001", "T001-W1-C003"]

def run_one(cand_id, vh, vl, outdir):
    os.makedirs(outdir, exist_ok=True)
    jp = os.path.join(JIN, f"{cand_id}.json")
    C.write_protenix_json(cand_id, vh, vl, AG, jp, seed=37)
    t0 = time.time()
    gpu_before = C.gpu_free_mib()
    cmd = [PROTENIX, "pred", "-i", jp, "-o", outdir, "--seeds", "37",
           "--sample", "1", "--use_msa", "false", "-n", "protenix_base_default_v1.0.0"]
    log = os.path.join(LOGS, f"protenix_{cand_id}.log")
    with open(log, "w") as lf:
        lf.write(" ".join(cmd) + "\n\n")
        lf.flush()
        r = subprocess.run(cmd, stdout=lf, stderr=subprocess.STDOUT)
    wall = time.time() - t0
    gpu_after = C.gpu_free_mib()
    return {"cmd": cmd, "returncode": r.returncode, "wall_s": round(wall,1),
            "gpu_free_before_mib": gpu_before, "gpu_free_after_mib": gpu_after,
            "log": log, "json": jp}

def find_output_pdbs(outdir):
    pdbs = []
    for root, _, files in os.walk(outdir):
        for f in files:
            if f.endswith(".pdb") and ("rank" in f or "model" in f or "pred" in f or f == f"{os.path.basename(root)}.pdb"):
                pdbs.append(os.path.join(root, f))
    return sorted(pdbs)

def prodigy(pdb):
    out = subprocess.run(["/home/boltzmann10/anaconda3/bin/prodigy", pdb,
                          "--selection", "H", "L", "A", "--contact_list"],
                         capture_output=True, text=True, cwd=os.path.dirname(pdb))
    txt_file = os.path.join(RAW, os.path.basename(pdb).replace(".pdb","_prodigy.txt"))
    with open(txt_file,"w") as f: f.write(out.stdout + "\n--stderr--\n" + out.stderr)
    kd = None
    for line in out.stdout.splitlines():
        if "Predicted binding affinity" in line:
            kd = line.strip()
    return {"returncode": out.returncode, "kd_line": kd, "raw": txt_file}

def main():
    report = {"started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "pilot_ids": PILOT_IDS, "runs": {}}
    ok = True
    for cid in PILOT_IDS:
        vh, vl = (REF["VH"], REF["VL"]) if cid == "reference" else (W1[cid]["VH"], W1[cid]["VL"])
        outdir = os.path.join(OUT, cid)
        run_info = run_one(cid, vh, vl, outdir)
        report["runs"][cid] = run_info
        if run_info["returncode"] != 0:
            ok = False
            report["runs"][cid]["status"] = "PROTENIX_FAILED"
            continue
        pdbs = find_output_pdbs(outdir)
        report["runs"][cid]["output_pdbs"] = pdbs
        if not pdbs:
            ok = False
            report["runs"][cid]["status"] = "NO_OUTPUT_PDB"
            continue
        # verify: 3 chains, residue counts
        import e2_metrics as M
        best = pdbs[0]
        atoms = M.parse_pdb_atoms(best)
        chains = M.chain_residues(atoms)
        info = {c: len(v) for c, v in chains.items()}
        report["runs"][cid]["chains"] = info
        # per-residue confidence summary (bfactor column in Protenix pdb = plddt)
        bfs = {}
        for c, res in chains.items():
            bfs[c] = round(float(sum(r[3] for r in res)/len(res)), 1)
        report["runs"][cid]["mean_plddt_per_chain"] = bfs
        # Prodigy
        pr = prodigy(best)
        report["runs"][cid]["prodigy"] = pr
        report["runs"][cid]["status"] = "OK" if pr["returncode"]==0 else "PRODIGY_FAILED"
        if pr["returncode"]!=0: ok=False
    report["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    report["pilot_ok"] = ok
    with open(os.path.join(LOGS, "pilot_report.json"),"w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1))
    sys.exit(0 if ok else 2)

if __name__ == "__main__":
    main()
