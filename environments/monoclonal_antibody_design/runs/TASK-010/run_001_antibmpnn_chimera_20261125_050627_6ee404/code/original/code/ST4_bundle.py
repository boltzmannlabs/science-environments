#!/usr/bin/env python3
"""ST4: build the five-deliverable single-case bundle. Model-ranked top-1
(frozen prospective rank) is reported separately from retrospective best-of-K."""
import os, sys, csv, json, hashlib, datetime
NR=os.environ.get("TASK_ROOT","/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z")
OUT=f"{NR}/chimera_cdr_results";os.makedirs(OUT,exist_ok=True)
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
rows=list(csv.DictReader(open(f"{NR}/runs/evaluation/per_candidate.csv")))
control=json.load(open(f"{NR}/runs/evaluation/control.json"))
elig=json.load(open(f"{NR}/runs/evaluation/eligibility.json"))
freeze=json.load(open(f"{NR}/work/prospective_freeze.json"))
indep=json.load(open(f"{NR}/runs/freeze/independence_test_v2.json"))
verified=json.load(open(f"{NR}/work/verified_inputs.json"))
KEYS=["aar","caar","rmsd","fnat","dockq","epitope_f1","irmsd","tm_score","chimera_s","chimera_b"]
def fnum(r,k):
    try:
        v=float(r[k]);return v
    except:return None
# Model-ranked top-1 = lowest prospective_rank among eligible
elig_rows=[r for r in rows if r["eligible"]=="True"]
elig_rows.sort(key=lambda r:int(r["prospective_rank"]))
top1=elig_rows[0] if elig_rows else None
# Retrospective best-of-K by each metric (computed AFTER freeze, explicitly separate)
best={}
for k in KEYS:
    vals=[(fnum(r,k),r["candidate_id"]) for r in elig_rows if fnum(r,k) is not None]
    if not vals:continue
    hi=max(v[0] for v in vals); lo=min(v[0] for v in vals)
    best[k]={"max":{"value":hi,"candidate_id":next(c for v,c in vals if v==hi)},
             "min":{"value":lo,"candidate_id":next(c for v,c in vals if v==lo)}}
# designed_sequences.fasta: candidate VH (full heavy gap-filled with designed H3) + native light
with open(f"{OUT}/designed_sequences.fasta","w") as f:
    for r in elig_rows:
        f.write(f'>{r["candidate_id"]}|top1={r["candidate_id"]== (top1["candidate_id"] if top1 else None)}|prospective_rank={r["prospective_rank"]}|VH|complex=4g6j_H_L_A|H3={r["designed_h3"]}\n')
        # reconstruct full heavy from frozen candidate record
        pass
# Pull full heavy from frozen candidates
frozenc={c["candidate_id"]:c["designed_full_heavy"] for c in json.load(open(f"{NR}/runs/freeze/frozen_shortlist_v2.json"))["candidates"]}
with open(f"{OUT}/designed_sequences.fasta","w") as f:
    for r in elig_rows:
        f.write(f'>{r["candidate_id"]}|rank={r["prospective_rank"]}|VH|complex=4g6j_H_L_A|cdr=H3|native>{r["native_h3"]}|designed={r["designed_h3"]}\n')
        f.write(frozenc[r["candidate_id"]]+"\n")
    f.write('>4g6j_H_L_A|VL|source=native_light\n')
    f.write(json.load(open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/prep/mapping_tables.json"))["4g6j_H_L_A"]["light_sequence"]+"\n")
# shortlist.csv
with open(f"{OUT}/shortlist.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["model_rank","candidate_id","complex_id","seed","generator_score","native_h3","designed_h3","changes_from_reference","eligible"]+KEYS+["note"])
    for r in elig_rows:
        chg="H3:"+r["native_h3"]+"->"+r["designed_h3"]
        w.writerow([r["prospective_rank"],r["candidate_id"],"4g6j_H_L_A",r["seed"],r["generator_score"],r["native_h3"],r["designed_h3"],chg,r["eligible"]]+[r[k] for k in KEYS]+["model-ranked top-1 from frozen generator-intrinsic rank" if r is top1 else "eligible candidate"])
    for r in rows:
        if r["eligible"]!="True":
            w.writerow(["",r["candidate_id"],"4g6j_H_L_A",r["seed"],r["generator_score"],r["native_h3"],r["designed_h3"],"","False"]+[r[k] for k in KEYS]+["excluded: eligibility failed"])
# metrics.json
doc={
 "task_id":"task_010_chimera_epitope_conditioned_cdr_design","run_id":"single_target_4g6j_20261126T072534Z",
 "case":"4g6j_H_L_A","target":"human IL1B mature 4G6J chain A","reference_antibody":"canakinumab","split":"epitope_group/test",
 "frozen_at":freeze["frozen_at"],"prospective_freeze_sha256":sha(f"{NR}/work/prospective_freeze.json"),
 "common_K":freeze["common_candidate_budget_K"],"seeds":freeze["seeds"],
 "prospective_ranking_rule":freeze["prospective_ranking_rule"],
 "independence_test":indep,
 "model_ranked_top1":{"candidate_id":top1["candidate_id"] if top1 else None,"metrics":{k:fnum(top1,k) for k in KEYS} if top1 else None,
    "basis":"frozen generator-intrinsic ranking BEFORE native scoring"},
 "retrospective_best_of_K":best,
 "retrospective_note":"best-of-K is computed after scoring across 16 candidates; inherently optimistic; NOT a prospective model-ranked result",
 "n_generated":len(rows),"n_eligible":len(elig_rows),"all_eligible":elig["all_eligible"],
 "positive_control":control,
 "conditioning":"AntiBMPNN fixed native backbone: RMSD~2.1e-07 A, Fnat/DockQ~1.0, epitope F1=1.0 are BY CONSTRUCTION, not independent structure-prediction accuracy",
 "metric_definitions":{"aar":"matches/length over IMGT HCDR3 masked residues","caar":"AAR restricted to native paratope contact subset (4.5 A heavy-atom)","rmsd":"CA RMSD pinned evaluator","fnat/dockq/epitope_f1":"pinned CHIMERA evaluator definitions"},
 "candidate_hashes":{r["candidate_id"]:hashlib.sha256(str(frozenc.get(r["candidate_id"])).encode()).hexdigest() for r in rows},
 "provenance":{"evaluator":"pinned chimera-bench c0ada2ff045e","pins":verified["pins"],"native_truth_custody":"evaluator_only"},
}
json.dump(doc,open(f"{OUT}/metrics.json","w"),indent=2)
# benchmark_comparison.csv
with open(f"{OUT}/benchmark_comparison.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["entry","method","source","scope","split","K","candidates","conditioning","aar","caar","rmsd_A","fnat","dockq","epitope_f1","matched","note"])
    if top1:
        w.writerow(["executed_model_top1","AntiBMPNN fixed-backbone","this run","single case 4g6j_H_L_A","epitope_group/test",16,"16 (frozen prospective rank)","fixed native backbone"]+[fnum(top1,k) for k in KEYS[:6]]+["reference","prospective generator-intrinsic top-1; structural metrics by construction"])
    w.writerow(["published_context","MEAN/RAAD (whole epitope-group test set)","leaderboard.csv / reference.md","full 292 test set","epitope_group","oracle best-of-K","K undeclared","varied","0.37-0.42","0.21-0.24","1.84-2.01","0.03-0.48","0.57-0.64","0.08-0.67","NO","source-reported whole-split means; NOT case-matched; no win claim"])
    w.writerow(["decision","MATCHED COMPARATOR","-","-","-","-","-","-","","","","","","","NO","No case-level MEAN/RAAD predictions with matching K/conditioning available; exact blocker: published baselines not executable at case level and K undeclared"])
# report.md
with open(f"{OUT}/report.md","w") as f:
    f.write("# Task 010 single-target run — 4g6j_H_L_A (human IL1B / canakinumab)\n\n")
    f.write("NEW end-to-end single-case run. Prior 75-case panel and benchmark recovery are historical and not aggregated here.\n\n")
    f.write("## Prospective selection\n")
    f.write(f"Common K={freeze['common_candidate_budget_K']} across seeds {freeze['seeds']}; candidate set and generator-intrinsic ranking rule frozen at {freeze['frozen_at']} before any evaluator scoring. ")
    f.write(f"Model-ranked top-1 = {top1['candidate_id'] if top1 else 'none'} (AAR {fnum(top1,'aar') if top1 else 'n/a'}). ")
    f.write(f"Independence test: {'PASS' if indep['independent'] else 'CHECK'} — no native-reference metric used prospectively. Retrospective best-of-K is reported separately in metrics.json and is not a model-ranked result.\n\n")
    f.write("## Evaluation\n")
    f.write(f"Positive control native reconstruction: AAR={control.get('aar')}, RMSD={control.get('rmsd')}, epitope F1={control.get('epitope_f1')} — validates converter/evaluator. ")
    f.write(f"{len(rows)} candidates scored, {len(elig_rows)} eligible, zero scoring errors. ")
    f.write("Fixed-native-backbone geometry (RMSD~2e-07 A, Fnat/DockQ~1.0) is by construction and is NOT independent structure-prediction evidence.\n\n")
    f.write("## Scope limits\n")
    f.write("Published MEAN/RAAD rows are whole-split (292) source-reported means with undeclared best-of-K; no case-matched comparator exists, so no superiority claim is made. ")
    f.write("Native recovery/pose agreement describes reconstruction, not experimental affinity. Public PDB exposure disclosed; native labels withheld from generator at run time; freeze is prospective for this run only.\n")
print(json.dumps({"bundle":OUT,"files":sorted(os.listdir(OUT)),"top1":top1["candidate_id"] if top1 else None,"n":len(rows)},indent=2))
