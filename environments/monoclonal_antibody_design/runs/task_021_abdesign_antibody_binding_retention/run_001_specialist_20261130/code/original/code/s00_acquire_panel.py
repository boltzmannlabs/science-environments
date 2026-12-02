#!/usr/bin/env python3
"""S0: acquire ORIGINAL AbDesign release CSVs under label isolation.

Writes:
  inputs/original/datasets_mut.csv, datasets_wt.csv, LICENSE.txt (raw, untouched)
  inputs/mutant_panel_unlabeled.csv   (affinity/label columns removed)
  inputs/evaluator_only/labels.csv    (labels + stable IDs; never given to scorers)
  inputs/source_acquisition.json      (hashes, counts, filter results, exposure record)
"""
import csv, hashlib, json, os, re, sys, urllib.request, datetime

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z"
SRC = os.path.join(ROOT, "src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z")
IN = os.path.join(SRC, "inputs")
ORIG = os.path.join(IN, "original")
EVAL = os.path.join(IN, "evaluator_only")
for d in (ORIG, EVAL):
    os.makedirs(d, exist_ok=True)

FOLDER = "1vF568s3Ge-fCQ-8-oAJIEH3BLr3O3k6H"
HTML = os.path.join(ROOT, "research", "provider_drive_folder.html")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


FILE_IDS = {
    "datasets_mut.csv": "1IBgVQXrL2_GWPfPiLnKN1VeZamA2FTqm",
    "datasets_wt.csv": "1f3X3fXxoYVu5Q64Tj5zxCWFDu409RyhS",
    "LICENSE.txt": "11rBs65vPdvkbZ6cO2HRz5uyCq9Ek_rsd",
}


def get_urls():
    return {k: [v] for k, v in FILE_IDS.items()}


def download(name, fid):
    dst = os.path.join(ORIG, name)
    want_real = name.endswith(".csv")
    if os.path.exists(dst) and os.path.getsize(dst) > 0:
        head = open(dst, "rb").read(512).lower()
        valid_csv = b"dataset" in head and b"pdb_name" in head
        if (want_real and valid_csv) or (not want_real):
            return {"path": dst, "cached": True, "bytes": os.path.getsize(dst), "sha256": sha(dst)}
    url = f"https://drive.google.com/uc?export=download&id={fid}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = r.read()
        cookies = r.headers.get_all("Set-Cookie") or []
    # Large-file virus-scan confirm step
    if b"downloadWarning" in data or b"confirm=t" in data:
        m = re.search(rb"(?:confirm|confirmToken)=([A-Za-z0-9_-]+)", data)
        token = m.group(1).decode() if m else "t"
        cookie = "; ".join(c.split(";")[0] for c in cookies)
        req2 = urllib.request.Request(f"{url}&confirm={token}", headers={"User-Agent": "Mozilla/5.0", "Cookie": cookie})
        with urllib.request.urlopen(req2, timeout=300) as r:
            data = r.read()
    if want_real and (len(data) < 500 or (b"<html" in data[:500].lower())):
        raise RuntimeError(f"{name}: download returned HTML/empty ({len(data)} bytes): {data[:120]!r}")
    with open(dst, "wb") as f:
        f.write(data)
    return {"path": dst, "cached": False, "bytes": len(data), "sha256": sha(dst)}


candidates = get_urls()
chosen = {}
for name, ids in candidates.items():
    for fid in ids:
        try:
            chosen[name] = download(name, fid)
            chosen[name]["file_id"] = fid
            break
        except Exception as exc:
            chosen.setdefault(name, {"errors": []})["errors"].append(str(exc))
    if "bytes" not in chosen.get(name, {}):
        raise RuntimeError(f"failed to retrieve {name}: {chosen.get(name)}")

mut_path = os.path.join(ORIG, "datasets_mut.csv")
LBL_COLS = {"affinity", "affinity_type"}
with open(mut_path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    if not fields:
        raise RuntimeError("mutant CSV has no header")
    label_cols = [c for c in fields if c.lower() in LBL_COLS]
    panel_fields = [c for c in fields if c not in label_cols]
    rows = []
    eval_rows = []
    counts = {"all": 0, "AbDesign_5GGS": 0, "AbDesign_6XKR": 0, "other": 0}
    for i, row in enumerate(reader):
        counts["all"] += 1
        if row.get("dataset") == "AbDesign" and row.get("pdb_name") in ("5GGS", "6XKR"):
            counts[f"AbDesign_{row['pdb_name']}"] += 1
            sid = f"T21-{row['pdb_name']}-{i:04d}"
            pr = {c: row.get(c, "") for c in panel_fields}
            pr["stable_id"] = sid
            panel_rows = pr
            er = {"stable_id": sid, "pdb_name": row.get("pdb_name")}
            er.update({c: row.get(c, "") for c in label_cols})
            rows.append(panel_rows)
            eval_rows.append(er)
        else:
            counts["other"] += 1
    panel_out = os.path.join(IN, "mutant_panel_unlabeled.csv")
    with open(panel_out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["stable_id"] + panel_fields)
        w.writeheader(); w.writerows(rows)
    eval_out = os.path.join(EVAL, "labels.csv")
    with open(eval_out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(eval_rows[0].keys()) if eval_rows else ["stable_id", "pdb_name"])
        w.writeheader(); w.writerows(eval_rows)
    meta = {
        "retrieved_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source": "https://naturalantibody.com/ab-design/ (ORIGINAL AbDesign; AbDesign 2.0 excluded)",
        "folder": f"https://drive.google.com/drive/folders/{FOLDER}",
        "files": chosen,
        "csv_header": fields,
        "label_columns_quarantined": label_cols,
        "source_rows": counts,
        "frozen_panel_rows": len(rows),
        "evaluator_rows": len(eval_rows),
        "panel_csv": {"path": panel_out, "bytes": os.path.getsize(panel_out), "sha256": sha(panel_out)},
        "label_csv": {"path": eval_out, "bytes": os.path.getsize(eval_out), "sha256": sha(eval_out)},
        "label_exposure": ("Raw source download necessarily contains affinity label columns. They were written only "
                           "to inputs/original/datasets_mut.csv and inputs/evaluator_only/labels.csv and stripped from "
                           "inputs/mutant_panel_unlabeled.csv before any scorer/research assignment. This script does "
                           "NOT print any per-variant label value. Prior research received only label definitions, "
                           "never per-variant values."),
    }
with open(os.path.join(IN, "source_acquisition.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2)
print(json.dumps({"retrieved": {k: {kk: vv for kk, vv in v.items() if kk in ('bytes','sha256','cached')} for k, v in chosen.items()},
                  "counts": counts, "frozen_panel_rows": len(rows), "label_columns": label_cols,
                  "candidate_ids": [i for ids in candidates.values() for i in ids]}, indent=2))
