#!/usr/bin/env python3
"""Score task_013 (this run) reconstruct pools: per-CDR AAR under frozen convention.

AAR: length mismatch => 0; else identical-position fraction. 1-shot and
best-of-100 are separate executions. Per-CDR maxima may belong to different
sequences and are labelled as such. Protected framework/VL are excluded.
"""
import csv, json, hashlib
from pathlib import Path

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
NATIVE = {"HCDR1": "GYIFSNYW", "HCDR2": "ILPGSGST", "HCDR3": "ARYFFGSSPNWYFDV"}
POS = {"HCDR1": (26, 33), "HCDR2": (51, 58), "HCDR3": (97, 111)}
ALLOWED_LEN = {"HCDR1": 8, "HCDR2": 8, "HCDR3": 15}


def aar(pred, nat):
    if not pred or len(pred) != len(nat):
        return 0.0
    return sum(a == b for a, b in zip(pred, nat)) / len(nat)


def score(name, csv_path, keys):
    rows = list(csv.DictReader(open(csv_path)))
    per = {k: [] for k in keys}
    seqs = {k: [] for k in keys}
    length_ok = {k: 0 for k in keys}
    for r in rows:
        for k in keys:
            s = r[k.lower()].strip()
            per[k].append(aar(s, NATIVE[k]))
            seqs[k].append(s)
            length_ok[k] += int(len(s) == ALLOWED_LEN[k])
    out = {"pool": name, "n": len(rows), "source_sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest()}
    for k in keys:
        vals = per[k]
        out[k] = {
            "mean_aar": round(sum(vals)/len(vals), 4),
            "max_aar": round(max(vals), 4),
            "max_seed": vals.index(max(vals)) + 1,
            "full_recovery_count": sum(v == 1.0 for v in vals),
            "allowed_length_count": length_ok[k],
            "n_at_max": sum(v == max(vals) for v in vals),
        }
    # joint recovery for hcdr123 = length-weighted over all three designed positions of ONE sequence
    if set(keys) == set(NATIVE):
        joint = []
        for i in range(len(rows)):
            total = sum(len(NATIVE[k]) for k in keys)
            match = sum(aar(seqs[k][i], NATIVE[k]) * len(NATIVE[k]) for k in keys)
            joint.append(match / total)
        out["joint_hcdr123_aar"] = {"mean": round(sum(joint)/len(joint), 4),
                                    "max": round(max(joint), 4),
                                    "max_seed": joint.index(max(joint)) + 1}
    # uniqueness
    for k in keys:
        out[k]["unique_sequences"] = len(set(seqs[k]))
    return out, rows


def main():
    out = {}
    out["hcdr3_1shot"], _ = score("igdesign_hcdr3_1shot", RUN/"runs/pools/hcdr3_1shot.csv", ["HCDR3"])
    out["hcdr3_100"], _ = score("igdesign_hcdr3_100", RUN/"runs/pools/hcdr3_pool.csv", ["HCDR3"])
    out["hcdr123_1shot"], _ = score("igdesign_hcdr123_1shot", RUN/"runs/pools/hcdr123_1shot.csv", list(NATIVE))
    out["hcdr123_100"], rows123 = score("igdesign_hcdr123_100", RUN/"runs/pools/hcdr123_pool.csv", list(NATIVE))
    meta = {
        "task_id": "task_013_c5_igdesign_cdr_redesign",
        "run_id": "run_001_subagent_20261128T051639Z",
        "convention": "length mismatch=0 else identical-position fraction; native present in evaluator",
        "scopes": {"HCDR1": "VH 26-33", "HCDR2": "VH 51-58", "HCDR3": "VH 97-111"},
        "protected": "VL entire chain; VH outside declared mask; framework-CDR junctions locked",
        "note": "1-shot and best-of-100 are separate executions. Per-CDR maxima may belong to different sequences. Joint recovery is length-weighted over one sequence.",
        "pools": out,
    }
    (RUN/"analysis/aar_evaluation.json").write_text(json.dumps(meta, indent=2))
    # CSV: one row per sample per scope with AAR
    with open(RUN/"analysis/aar_samples.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["scope","sample_index","cdr","sequence","native","aar","length_ok"])
        for label, path, keys in [
            ("hcdr3_1shot", RUN/"runs/pools/hcdr3_1shot.csv", ["HCDR3"]),
            ("hcdr3_100", RUN/"runs/pools/hcdr3_pool.csv", ["HCDR3"]),
            ("hcdr123_1shot", RUN/"runs/pools/hcdr123_1shot.csv", list(NATIVE)),
            ("hcdr123_100", RUN/"runs/pools/hcdr123_pool.csv", list(NATIVE))]:
            for i, r in enumerate(csv.DictReader(open(path)), 1):
                for k in keys:
                    s = r[k.lower()].strip()
                    w.writerow([label, i, k, s, NATIVE[k], round(aar(s, NATIVE[k]),4), int(len(s)==ALLOWED_LEN[k])])
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk in ("n","HCDR1","HCDR2","HCDR3","joint_hcdr123_aar")} for k, v in out.items()}, indent=2))


if __name__ == "__main__":
    main()
