import json, shutil, hashlib
from pathlib import Path

root = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
outdir = root / "execution" / "imports"
outdir.mkdir(parents=True, exist_ok=True)

for worker in ["antigen-researcher-v2", "monoclonal-evidence-reviewer-v2"]:
    src = root / "research" / worker / "record.json"
    rec = json.loads(src.read_text())
    orig_sha = hashlib.sha256(src.read_bytes()).hexdigest()
    inside, outside = [], []
    for a in rec.get("artifacts", []):
        p = Path(a["path"])
        if not p.is_absolute():
            p = root / p
        try:
            p.resolve().relative_to(root)
            inside.append(a)
        except ValueError:
            outside.append(a)
    rec["artifacts"] = inside
    rec["import_note"] = (
        f"Imported from {src} (sha256 {orig_sha}) with artifacts filtered to task-root paths for ledger import; "
        f"{len(outside)} external artifacts removed from the artifacts array only — their paths and digests remain "
        f"recorded verbatim inside the findings/sources of this record and in the original file. No finding, blocker, "
        f"status or native_run_id was altered."
    )
    dst = outdir / f"{worker}.import.json"
    dst.write_text(json.dumps(rec, indent=1))
    print(worker, "inside:", len(inside), "outside:", len(outside), "->", dst)
print("done")