#!/usr/bin/env python3
"""EV.protenix phase A (v2): per-record tasks.json + patched MSA files.

Matched conditions (frozen): identical construct (candidate VH, candidate VL,
PD-1 Q15116 25-150), chain order H,L,A for every record INCLUDING comparators;
MSA = stage-0 paired/unpaired A3Ms with ONLY the query row replaced by the
record sequence; homolog rows carry all-gap in the CDR-H3/L3 window columns
(verified), so no homolog editing is needed. Length classes:
  - candidates (VH 118 / VL 108): pure query-row replace.
  - H965 (VH 117, VL 108) and D12 (VH 118, VL 107): drop ONE master gap column
    from ALL rows at the CDR window start of the shortened chain's files, then
    replace query row (keeps alignment columns register-consistent for the
    108/118 master; the dropped column is a CDR-window column, all-gap in
    homologs, so no homolog signal is removed).
Antigen MSA (files "2/*") is byte-identical across all 48 records (copy).

v1 of this script misread the paired-MSA layout and was never executed;
preserved as ev_protenix_prep_v1_wronglayout.py.bak.
Run with protenix_fresh python.
"""
import json, os, shutil

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")
MSA_SRC = os.path.join(BASE, "runs", "stage0", "prot_out", "stage0_fab_pd1", "msa")

PD1 = "LDSPDRPWNPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQIKESLRAELRVTERRAE"
S0_VH = "EVQLLESGGGLVQPGGSLRLSCAASGFTFSSYAMSWVRQAPGKGLEWVSAISGSGGSTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCAKGGGSGGGSSWGQGTLVTVSS"
S0_VL = "DIQMTQSPSTLSASVGDRVTITCRASQSISSWLAWYQQKPGKAPKLLIYDASSLESGVPSRFSGSGSGTEFTLTISSLQPDDFATYYCGGGSGGGSGSFGQGTKVEIK"

# CDR windows in master columns (1-based inclusive): H3 99-107, L3 89-98
WIN = {"1": (99, 107), "0": (89, 98)}

def records(path):
    recs, hdr, buf = [], None, []
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith(">"):
            if hdr is not None:
                recs.append((hdr, "".join(buf)))
            hdr, buf = line, []
        elif line:
            buf.append(line)
    if hdr is not None:
        recs.append((hdr, "".join(buf)))
    return recs

def master_positions(row):
    """Map master column (1-based) -> absolute index in row (0-based)."""
    m = []
    for i, ch in enumerate(row):
        if not ch.islower():
            m.append(i)
    return m

def write_records(path, recs):
    with open(path, "w") as f:
        for h, s in recs:
            f.write(h + "\n" + s + "\n")

def build_chain_msa(dst, chain_idx, new_query, drop_one_gap):
    """Patch one chain's pairing+non_pairing a3m. Returns stats."""
    stats = {}
    for fname in ("pairing.a3m", "non_pairing.a3m"):
        recs = records(os.path.join(MSA_SRC, chain_idx, fname))
        drop_col = None
        if drop_one_gap:
            # The query row is ungapped. Drop the CDR-window-start master column
            # (col 'lo') from every row: it is all-gap in homologs (verified),
            # so homolog signal is untouched; the master simply shrinks by one.
            q = recs[0][1]
            mp = master_positions(q)
            lo, hi = WIN[chain_idx]
            drop_col = mp[lo - 1]
        out = []
        n_gap_dropped = n_lowercased = 0
        for h, s in recs:
            if h == ">query":
                out.append((h, new_query))
            elif drop_col is None:
                out.append((h, s))
            else:
                ch = s[drop_col]
                if ch == "-":
                    out.append((h, s[:drop_col] + s[drop_col + 1:]))
                    n_gap_dropped += 1
                else:
                    # preserve the residue as an insertion relative to the new
                    # (shorter) query master: lowercase it in place
                    out.append((h, s[:drop_col] + ch.lower() + s[drop_col + 1:]))
                    n_lowercased += 1
        stats[fname] = stats[fname] if fname in stats else {}
        stats[fname]["gap_dropped"] = n_gap_dropped
        stats[fname]["residue_lowercased"] = n_lowercased
        write_records(os.path.join(dst, f"{chain_idx}_{fname}"), out)
        stats[fname] = {"n": len(out), "dropped_col_idx": drop_col}
    return stats

m = json.load(open(os.path.join(OUT, "ev_manifest.json")))
pool = json.load(open(os.path.join(OUT, "ev_eval_pool.json")))["eval_pool"]
recs = {r["candidate_id"]: r for r in m["records"]}

all_stats = {}
for cid in pool:
    rec = recs[cid]
    d = os.path.join(OUT, "protenix", cid)
    msa_dir = os.path.join(d, "msa")
    os.makedirs(msa_dir, exist_ok=True)
    st = {"vh": build_chain_msa(msa_dir, "1", rec["vh"], drop_one_gap=(len(rec["vh"]) == 117)),
          "vl": build_chain_msa(msa_dir, "0", rec["vl"], drop_one_gap=(len(rec["vl"]) == 107))}
    # antigen byte-identical
    for fname in ("pairing.a3m", "non_pairing.a3m"):
        shutil.copyfile(os.path.join(MSA_SRC, "2", fname), os.path.join(msa_dir, f"2_{fname}"))
    all_stats[cid] = st
    tasks = [{
        "name": f"ev_{cid}",
        "sequences": [
            {"proteinChain": {"count": 1, "sequence": rec["vh"],
                              "pairedMsaPath": os.path.join(msa_dir, "1_pairing.a3m"),
                              "unpairedMsaPath": os.path.join(msa_dir, "1_non_pairing.a3m")}},
            {"proteinChain": {"count": 1, "sequence": rec["vl"],
                              "pairedMsaPath": os.path.join(msa_dir, "0_pairing.a3m"),
                              "unpairedMsaPath": os.path.join(msa_dir, "0_non_pairing.a3m")}},
            {"proteinChain": {"count": 1, "sequence": PD1,
                              "pairedMsaPath": os.path.join(msa_dir, "2_pairing.a3m"),
                              "unpairedMsaPath": os.path.join(msa_dir, "2_non_pairing.a3m")}},
        ],
    }]
    with open(os.path.join(d, "tasks.json"), "w") as f:
        json.dump(tasks, f, indent=1)

json.dump(all_stats, open(os.path.join(OUT, "protenix_msa_stats.json"), "w"), indent=1)
print(f"built {len(pool)} task dirs with patched MSAs")
print("sample:", json.dumps(all_stats[pool[0]]["vh"]["pairing.a3m"]))
print("H965 vh stats:", json.dumps(all_stats["comparator_H965"]["vh"]["pairing.a3m"]))
print("D12 vl stats:", json.dumps(all_stats["comparator_D12"]["vl"]["pairing.a3m"]))
