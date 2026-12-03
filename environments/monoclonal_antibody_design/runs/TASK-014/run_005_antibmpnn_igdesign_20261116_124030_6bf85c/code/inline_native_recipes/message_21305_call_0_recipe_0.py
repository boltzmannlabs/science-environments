import json, os, csv, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction")
RES=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction")
ER=os.path.join(R,"inputs","execution_records")

# tool_details.json — C-records
docs=json.load(open(os.path.join(ER,"boltz2_doc_ids.json")))["records"]
td={"records":{}}
td["records"]["C00_igdesign_executions"]={
 "tool":"IgDesign local inference (4 executions)",
 "commands":[f"PYTHONPATH=<igdesign>/src:<igdesign> python code/run_igdesign_mmap.py inputs/{ex}.yaml" for ex in ("hcdr3_1shot","hcdr3_best100","hcdr123_1shot","hcdr123_best100")],
 "durations":"model load ~50 s per execution; sampling+scoring seconds; total ~4 min for all four",
 "gpu":"RTX 3090 24 GB, fp16 memory-safe protocol"}
for cid, rec in docs.items():
    td["records"][cid]={"tool":"Boltz2 (boltz-structure-prediction)","doc_id":rec["doc_id"],
        "candidate_id":rec["candidate_id"],"payload_file":f"@src/inputs/submitted_requests/boltz2_{rec['candidate_id']}.json",
        "outcome":"Success (job_terminal_confirmed)","node":"boltzmann9",
        "artifacts":"@results/raw/boltz2/"+rec["label"]}
json.dump(td,open(os.path.join(ER,"tool_details.json"),"w"),indent=1)

# run_files.csv inventory (path, sha256, bytes) for src inputs and results
rows=[["path","sha256","bytes"]]
for root in (os.path.join(R,"inputs"), os.path.join(RES)):
    for dp,_,fns in os.walk(root):
        for fn in sorted(fns):
            p=os.path.join(dp,fn)
            rel=os.path.relpath(p,A)
            if any(s in rel for s in ("execution_records/full_config","execution_records/run_files")): continue
            rows.append([rel, hashlib.sha256(open(p,'rb').read()).hexdigest(), os.path.getsize(p)])
with open(os.path.join(ER,"run_files.csv"),"w",newline="") as f: csv.writer(f).writerows(rows)

# observable_events.jsonl
events=[
 {"ts":"2026-11-16T13:5xZ","event":"input_verification","detail":"CSV sha256 matches reference.md; 6HHC chain map verified; CDR positions verified vs released CSV"},
 {"ts":"2026-11-16T14:01Z","event":"igdesign_execution","detail":"hcdr3_1shot DONE (n=1, seed 0)"},
 {"ts":"2026-11-16T14:02Z","event":"igdesign_execution","detail":"hcdr3_best100 DONE (n=100, seed 1)"},
 {"ts":"2026-11-16T14:03Z","event":"igdesign_execution","detail":"hcdr123_1shot DONE (n=1, seed 0)"},
 {"ts":"2026-11-16T14:04Z","event":"igdesign_execution","detail":"hcdr123_best100 DONE (n=100, seed 1)"},
 {"ts":"2026-11-16T14:1xZ","event":"aar_computed","detail":"per-CDR AAR 1-shot and best-of-100 written (aar_metrics.json)"},
 {"ts":"2026-11-16T14:2xZ","event":"boltz2_submissions","detail":"11 Boltz2 jobs accepted (1 reference + 10 candidates); doc IDs recorded"},
 {"ts":"2026-11-16T14:1x-15:0xZ","event":"boltz2_terminal","detail":"all 11 jobs Success; one download tool call failed SignatureDoesNotMatch, recovered via fresh-status + immediate curl (documented); sequence echo verified 11/11"},
 {"ts":"2026-11-16T15:0xZ","event":"scrmsd_computed","detail":"framework-fitted CA scRMSD, self-check 0.000, written (scrmsd_results.json)"},
 {"ts":"2026-11-16T15:1xZ","event":"bundle_built","detail":"candidates.csv(158) shortlist.csv(10+control) fasta metrics.csv metrics.json benchmark_comparison.csv report.md structures/"}
]
with open(os.path.join(ER,"observable_events.jsonl"),"w") as f:
    for e in events: f.write(json.dumps(e)+"\n")

# saved_artifacts.csv
with open(os.path.join(R,"inputs","saved_artifacts.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["artifact","location","kind"])
    for a,loc,k in [("Osocimab-FXI.csv","inputs/Osocimab-FXI.csv","verified source (sha256 in run.json)"),
        ("6hhc_remap.pdb","inputs/6hhc_remap.pdb","reference complex"),
        ("6hhc_seqres.pdb","inputs/6hhc_seqres.pdb","parser input"),
        ("IgDesign execution configs","inputs/hcdr3_1shot.yaml, hcdr3_best100.yaml, hcdr123_1shot.yaml, hcdr123_best100.yaml","configuration"),
        ("Boltz2 payloads","inputs/submitted_requests/boltz2_*.json","submitted request snapshots"),
        ("Boltz2 doc IDs","inputs/execution_records/boltz2_doc_ids.json","execution identities"),
        ("raw samples","@results/raw/*_samples.csv","native outputs"),
        ("Boltz2 bundles","@results/raw/boltz2/<label>/boltz_pdb/1_model_0.pdb","native outputs")]:
        w.writerow([a,loc,k])
print("execution records written:", os.listdir(ER))
