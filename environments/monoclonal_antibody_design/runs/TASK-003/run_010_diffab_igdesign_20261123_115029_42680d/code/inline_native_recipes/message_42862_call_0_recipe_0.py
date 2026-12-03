from pathlib import Path
import json
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
RUNROOT = str(root)
LOCK='/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock'

# ---------- COND-2: dual-cap selection extension ----------
sel = f'''#!/usr/bin/env python3
"""EV.select run004 dual-cap extension (COND-2).

Frozen rank rule identical to ev_select_frozen_copy.py (cd29f5cd rebased):
  1. best ipTM (higher), 2. epitope-overlap (higher), 3. fewer liability flags,
  4. larger min comparator CDR-H3 edit distance; stable id tiebreak.
NEW: BOTH shortlist readings emitted:
  - cap_then_fill (frozen prior behavior): lane cap 4, overflow fills to 10
  - strict_cap: lane cap 4 hard (no overflow fill; shortlist may be < 10)
Comparators never shortlisted. Selection freeze timestamp written BEFORE any
refinement/concordance outcome inspection (stop condition of G1.S1).
"""
import csv, json, os, time
BASE = "{RUNROOT}"
OUT = os.path.join(BASE, "runs", "EVAL")
RES = os.path.join(BASE, "pd1_results")
os.makedirs(RES, exist_ok=True)

ifc = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_iface.csv")))}}
sm = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_seqmetrics.csv")))}}
gs = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_gateseq.csv")))}}
cands = [c for c in ifc if not c.startswith("comparator")]

def key(c):
    r = ifc[c]
    return (float(r["best_iptm"]), float(r["epitope_overlap_fraction"]),
            -int(gs[c]["n_liability_flags"]), int(sm[c]["h3_min_editdist"]), c)
ranked = sorted(cands, key=key, reverse=True)
LANE_CAP, SIZE = 4, 10

# reading 1: cap-then-fill (prior frozen behavior)
sl_a, lane_count, overflow = [], {{}}, []
for c in ranked:
    lane = ifc[c]["workflow"]
    if lane_count.get(lane, 0) < LANE_CAP:
        sl_a.append(c); lane_count[lane] = lane_count.get(lane, 0) + 1
        if len(sl_a) == SIZE: break
    else:
        overflow.append(c)
if len(sl_a) < SIZE:
    for c in overflow:
        sl_a.append(c)
        if len(sl_a) == SIZE: break
# reading 2: strict cap (no fill)
sl_b, lane_count_b, overflow_b = [], {{}}, []
for c in ranked:
    lane = ifc[c]["workflow"]
    if lane_count_b.get(lane, 0) < LANE_CAP:
        sl_b.append(c); lane_count_b[lane] = lane_count_b.get(lane, 0) + 1
        if len(sl_b) == SIZE: break
    else:
        overflow_b.append(c)

freeze_ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def rows_for(sl):
    rows = []
    for rank, c in enumerate(sl, 1):
        r, s, g = ifc[c], sm[c], gs[c]
        rows.append({{"rank": rank, "candidate_id": c, "workflow": r["workflow"],
            "protenix_best_iptm": r["best_iptm"], "protenix_best_plddt": r["best_plddt"],
            "cdr_h3l3_plddt": r["cdr_h3l3_plddt"],
            "epitope_overlap_fraction": r["epitope_overlap_fraction"],
            "contacts_ca_lt6_pairs": r["contacts_ca_lt6_pairs"], "paratope_n": r["paratope_n"],
            "n_liability_flags": g["n_liability_flags"],
            "h3_editdist_h965": s["h3_editdist_h965"], "h3_editdist_d12": s["h3_editdist_d12"],
            "h3_min_editdist": s["h3_min_editdist"],
            "near_duplicate": s["near_duplicate"],
            "ag_rmsd_max_vs_best_pose": r["ag_rmsd_max_vs_best"],
            "boltz2_iptm": "", "boltz2_concordant": ""}})
    return rows

rows_a, rows_b = rows_for(sl_a), rows_for(sl_b)
def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
write_csv(os.path.join(RES, "shortlist_cap_then_fill.csv"), rows_a)
write_csv(os.path.join(RES, "shortlist_strict_cap.csv"), rows_b)
# canonical deliverable shortlist.csv = strict-cap reading, labelled
write_csv(os.path.join(RES, "shortlist.csv"), rows_b)
with open(os.path.join(RES, "shortlist_README.txt"), "w") as f:
    f.write("shortlist.csv = strict-cap reading (cap 4/lane, no overflow fill).\\n"
            "shortlist_cap_then_fill.csv = cap-then-fill reading (prior frozen behavior).\\n"
            "Both readings emitted per COND-2; selection frozen at " + freeze_ts + " (UTC)\\n"
            "BEFORE refinement/concordance outcome inspection.\\n")

comp_rows = []
for c in ("comparator_H965", "comparator_D12"):
    r = ifc[c]
    comp_rows.append({{"candidate_id": c, "protenix_best_iptm": r["best_iptm"],
        "protenix_best_plddt": r["best_plddt"], "cdr_h3l3_plddt": r["cdr_h3l3_plddt"],
        "epitope_overlap_fraction": r["epitope_overlap_fraction"],
        "contacts_ca_lt6_pairs": r["contacts_ca_lt6_pairs"], "paratope_n": r["paratope_n"]}})

report = {{
    "node": "EV.select run004 dual-cap extension",
    "frozen_rule": "ipTM -> epitope-overlap -> liability count -> comparator distance; size 10, cap 4/lane",
    "selection_freeze_timestamp": freeze_ts,
    "ranked_candidates_considered": len(cands),
    "cap_then_fill": {{"shortlist": sl_a, "lane_counts": lane_count, "size": len(sl_a)}},
    "strict_cap": {{"shortlist": sl_b, "lane_counts": lane_count_b, "size": len(sl_b),
                    "overflow_beyond_lane_cap": overflow_b[:12]}},
    "comparators_labelled_not_shortlisted": comp_rows,
}}
json.dump(report, open(os.path.join(OUT, "ev_select_report_run004.json"), "w"), indent=1)
print(json.dumps({{"cap_then_fill": sl_a, "strict_cap": sl_b, "freeze": freeze_ts}}, indent=1))
'''
(root/'runs/EVAL/ev_select_run004.py').write_text(sel)

# ---------- C1 wrapper ----------
c1 = f'''#!/bin/bash
# G1.C1: collect both arms -> gateseq manifest -> gates -> eval pool (CPU)
set -eu
BASE={RUNROOT}
DIFFAB_PY=/home/boltzmann10/anaconda3/envs/diffab/bin/python
PROT_PY=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python
cd "$BASE/runs/W3" && $DIFFAB_PY w3_collect_run004.py > "$BASE/runs/W3/logs/w3_collect.log" 2>&1
cd "$BASE/runs/W2" && $DIFFAB_PY w2_collect_run004.py > "$BASE/runs/W2/logs/w2_collect.log" 2>&1
cd "$BASE/runs/EVAL" && $DIFFAB_PY ev_prep.py > ev_prep.log 2>&1
cd "$BASE/runs/EVAL" && $PROT_PY ev_gateseq.py > ev_gateseq.log 2>&1
echo C1_DONE
'''
(root/'runs/c1_run.sh').write_text(c1)

# ---------- E1 wrapper: protenix prep + fair screening ----------
e1 = f'''#!/bin/bash
# G1.E1: Protenix sequence-only screening, seed 101 x5, fair per-record lock admission
set -u
BASE={RUNROOT}
OUT=$BASE/runs/EVAL
PY=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python
PROT=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix
LOCK={LOCK}
LOG=$OUT/ev_screen_run004.log
N_EXPECT=$(python3 -c "import json;print(len(json.load(open('$OUT/ev_eval_pool.json'))['eval_pool']))")
cd "$OUT" || exit 1
$PY ev_protenix_prep.py > ev_protenix_prep.log 2>&1 || exit 1
echo "=== run004 fair screening driver start $(date -u +%FT%TZ) pid $$ pool=$N_EXPECT ===" >> "$LOG"
count_complete() {{ local a b; a=$(find "$1" -name "*.cif" 2>/dev/null | wc -l); b=$(find "$1" -name "*summary_confidence*.json" 2>/dev/null | wc -l); echo "$a $b"; }}
IDS=$(python3 -c "import json;print('\\n'.join(json.load(open('$OUT/ev_eval_pool.json'))['eval_pool']))")
for cid in $IDS; do
  d=$OUT/protenix/$cid
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ -f "$d/prot_out/.done" ] && [ "$n_cif" -eq 5 ] && [ "$n_conf" -eq 5 ]; then echo "[$(date -u +%T)] SKIP $cid" >> "$LOG"; continue; fi
  if [ -d "$d/prot_out" ]; then ts=$(date -u +%Y%m%dT%H%M%SZ); mv "$d/prot_out" "$d/prot_out.partial.$ts"; echo "[$(date -u +%T)] ARCHIVED partial $cid" >> "$LOG"; fi
  flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] WAIT $cid" >> "$LOG"; sleep 60; flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101" >> "$LOG" 2>&1; rc=$?; fi
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] DEFER $cid" >> "$LOG"; continue; fi
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ "$n_cif" -eq 5 ] && [ "$n_conf" -eq 5 ]; then touch "$d/prot_out/.done"; echo "[$(date -u +%T)] OK $cid" >> "$LOG"; else echo "[$(date -u +%T)] INCOMPLETE $cid cif=$n_cif conf=$n_conf rc=$rc" >> "$LOG"; fi
done
n_done=$(find "$OUT/protenix" -name ".done" 2>/dev/null | wc -l)
echo "done_records=$n_done/$N_EXPECT"
[ "$n_done" -ge "$N_EXPECT" ] || exit 75
'''
(root/'runs/e1_run.sh').write_text(e1)

# ---------- E2/E3 wrappers ----------
(root/'runs/e2_run.sh').write_text(f'''#!/bin/bash
set -eu
BASE={RUNROOT}
cd "$BASE/runs/EVAL"
/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python ev_iface.py > ev_iface.log 2>&1
/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python ev_scores.py > ev_scores.log 2>&1
echo E2_DONE
''')
(root/'runs/e3_run.sh').write_text(f'''#!/bin/bash
set -eu
BASE={RUNROOT}
cd "$BASE/runs/EVAL"
/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python ev_seqmetrics.py > ev_seqmetrics.log 2>&1
echo E3_DONE
''')

# ---------- S1 wrapper ----------
(root/'runs/s1_run.sh').write_text(f'''#!/bin/bash
set -eu
BASE={RUNROOT}
cd "$BASE/runs/EVAL"
/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python ev_select_run004.py
echo S1_DONE
''')

# ---------- E4 wrapper: refinement, shortlist + comparators ----------
e4 = f'''#!/bin/bash
# G1.E4: Protenix refinement tier seeds 101,102,103 x5 for shortlist + comparators
set -u
BASE={RUNROOT}
OUT=$BASE/runs/EVAL
PROT=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix
LOCK={LOCK}
LOG=$OUT/ev_refine_run004.log
cd "$OUT" || exit 1
count_complete() {{ local a b; a=$(find "$1" -name "*.cif" 2>/dev/null | wc -l); b=$(find "$1" -name "*summary_confidence*.json" 2>/dev/null | wc -l); echo "$a $b"; }}
IDS=$(python3 -c "
import csv
sl=[r['candidate_id'] for r in csv.DictReader(open('$BASE/pd1_results/shortlist.csv'))]
print('\\n'.join(sl+['comparator_H965','comparator_D12']))")
N=$(echo "$IDS" | wc -l)
echo "=== run004 refinement start $(date -u +%FT%TZ) records=$N ===" >> "$LOG"
for cid in $IDS; do
  d=$OUT/protenix/$cid
  if [ -f "$d/.refined" ]; then echo "[$(date -u +%T)] SKIP $cid" >> "$LOG"; continue; fi
  if [ -d "$d/prot_out" ]; then ts=$(date -u +%Y%m%dT%H%M%SZ); mv "$d/prot_out" "$d/prot_out.screen5.$ts"; echo "[$(date -u +%T)] ARCHIVED screen5 $cid" >> "$LOG"; fi
  flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101,102,103" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] WAIT $cid" >> "$LOG"; sleep 60; flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101,102,103" >> "$LOG" 2>&1; rc=$?; fi
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] DEFER $cid" >> "$LOG"; continue; fi
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ "$n_cif" -eq 15 ] && [ "$n_conf" -eq 15 ]; then touch "$d/.refined"; echo "[$(date -u +%T)] OK $cid 15/15" >> "$LOG"; else echo "[$(date -u +%T)] INCOMPLETE $cid cif=$n_cif conf=$n_conf" >> "$LOG"; fi
done
n_ref=$(find "$OUT/protenix" -name ".refined" 2>/dev/null | wc -l)
echo "refined_records=$n_ref/$N"
[ "$n_ref" -ge "$N" ] || exit 75
'''
(root/'runs/e4_run.sh').write_text(e4)

# ---------- E5 wrapper: boltz2 with flock (COND-7) ----------
e5 = f'''#!/bin/bash
# G1.E5: Boltz2 concordance for shortlist + comparators; per-record flock (COND-7)
set -u
BASE={RUNROOT}
OUT=$BASE/runs/EVAL
BZ=/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz
LOCK={LOCK}
LOG=$OUT/boltz2/bz_driver_run004.log
mkdir -p "$OUT/boltz2"
cd "$OUT" || exit 1
python3 "$OUT/bz_prep.py" > "$OUT/bz_prep.log" 2>&1
IDS=$(python3 -c "
import csv
sl=[r['candidate_id'] for r in csv.DictReader(open('$BASE/pd1_results/shortlist.csv'))]
print('\\n'.join(sl+['comparator_H965','comparator_D12']))")
N=$(echo "$IDS" | wc -l)
echo "=== run004 boltz2 start $(date -u +%FT%TZ) records=$N ===" >> "$LOG"
for cid in $IDS; do
  d=$OUT/boltz2/$cid
  y=$d/${{cid}}.yaml
  if [ -f "$d/.done" ]; then echo "[$(date -u +%T)] SKIP $cid" >> "$LOG"; continue; fi
  if [ ! -f "$y" ]; then echo "[$(date -u +%T)] NOYAML $cid" >> "$LOG"; continue; fi
  echo "[$(date -u +%T)] RUN $cid" >> "$LOG"
  flock -n -E 75 "$LOCK" -c "'$BZ' predict '$y' --out_dir '$d' --cache /home/boltzmann10/.boltz --model boltz2 --checkpoint /home/boltzmann10/.boltz/boltz2_conf.ckpt --accelerator gpu --devices 1 --num_workers 0 --preprocessing-threads 1 --recycling_steps 3 --sampling_steps 200 --diffusion_samples 1 --max_parallel_samples 1 --seed 37 --output_format pdb --write_full_pae --write_full_pde --no_kernels" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] WAIT $cid" >> "$LOG"; sleep 60; flock -n -E 75 "$LOCK" -c "'$BZ' predict '$y' --out_dir '$d' --cache /home/boltzmann10/.boltz --model boltz2 --checkpoint /home/boltzmann10/.boltz/boltz2_conf.ckpt --accelerator gpu --devices 1 --num_workers 0 --preprocessing-threads 1 --recycling_steps 3 --sampling_steps 200 --diffusion_samples 1 --max_parallel_samples 1 --seed 37 --output_format pdb --write_full_pae --write_full_pde --no_kernels" >> "$LOG" 2>&1; rc=$?; fi
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] DEFER $cid" >> "$LOG"; continue; fi
  if ls "$d"/boltz_results_${{cid}}/predictions/${{cid}}/confidence_${{cid}}_model_0.json >/dev/null 2>&1; then
    touch "$d/.done"; echo "[$(date -u +%T)] OK $cid" >> "$LOG"
  else
    echo "[$(date -u +%T)] NOCONF $cid rc=$rc" >> "$LOG"
  fi
done
python3 "$OUT/boltz2/bz_collect.py" >> "$LOG" 2>&1
n_done=$(find "$OUT/boltz2" -name ".done" 2>/dev/null | wc -l)
echo "boltz2_done=$n_done/$N"
[ "$n_done" -ge "$N" ] || exit 75
'''
(root/'runs/e5_run.sh').write_text(e5)
print('authored: ev_select_run004.py, c1, e1, e2, e3, s1, e4, e5 scripts')
import subprocess
for f in ['runs/EVAL/ev_select_run004.py']:
    r = subprocess.run(['python3','-m','py_compile',str(root/f)], capture_output=True, text=True)
    print(f, 'compile:', 'OK' if r.returncode==0 else r.stderr[:300])
for f in ['runs/c1_run.sh','runs/e1_run.sh','runs/e2_run.sh','runs/e3_run.sh','runs/s1_run.sh','runs/e4_run.sh','runs/e5_run.sh','runs/d1_run.sh','runs/d2_run.sh']:
    r = subprocess.run(['bash','-n',str(root/f)], capture_output=True, text=True)
    print(f, 'bash -n:', 'OK' if r.returncode==0 else r.stderr[:200])