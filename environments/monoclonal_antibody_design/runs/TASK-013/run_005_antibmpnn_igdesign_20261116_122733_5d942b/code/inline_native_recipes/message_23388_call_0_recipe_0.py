import hashlib
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
T = "task_013_c5_igdesign_cdr_redesign"
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    src, res = f"src/{T}/{run}", f"results/{T}/{run}"
    p = f"{src}/run.yaml"
    lines = open(p).read().splitlines()
    rj = sha(f"{res}/run.json")
    out, replaced = [], False
    for i, ln in enumerate(lines):
        if ln == "config:" and i+2 < len(lines) and "run.json" in lines[i+1]:
            out.append(ln); out.append(lines[i+1]); out.append(f"  sha256: {rj}"); replaced = True
            next(out_iter := iter([]), None)
            lines_iter = iter(range(i+2, len(lines)))
            next(lines_iter)  # consume old sha line
            out.extend(lines[j] for j in lines_iter)
            break
        out.append(ln)
    # fallback: simple line replace if pattern differs
    if not replaced:
        out = []
        for ln in lines:
            if ln.startswith("  sha256: ") and out and "run.json" in out[-2]:
                ln = f"  sha256: {rj}"; replaced = True
            out.append(ln)
    assert replaced, run
    open(p, "w").write("\n".join(out) + "\n")
    assert rj in open(p).read()
    print(run, "run.yaml run.json sha ->", rj[:16])
