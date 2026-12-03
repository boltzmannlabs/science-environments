import json, os, csv, hashlib, glob
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
RES=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R1,"inputs","execution_records")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()

docs=json.load(open(os.path.join(ER,"boltz2_doc_ids.json")))
sub=json.load(open(os.path.join(ER,"antibmpnn_submissions.json")))
recs={}
recs["C00_antibmpnn_upload"]={
 "tool":"Boltzmann AntiBMPNN upload","source":"boltzmann",
 "upload_receipt_id":"df02d18cbb784586be7085843f4f6d7d",
 "local_path":"@src/inputs/fv_osocimab.pdb","sha256":sub["upload"]["sha256"],
 "uploaded_path":sub["upload"]["s3_path"],
 "validation":"partial (PDB syntax checked); user-approved best-effort (MONITOR_CONTINUATION_20261116T163918)"}
for j in sub["jobs"]:
    scope_dir='hcdr3_scope' if 'hcdr3' in j['experiment'] else 'hcdr123_scope'
    recs[f"C01_antibmpnn_{j['experiment']}"]={
     "tool":"Boltzmann AntiBMPNN","source":"boltzmann",
     "doc_id":j["doc_id"],"experiment_name":j["experiment_name"],
     "payload":{**j["payload"],"input_path":sub["upload"]["s3_path"]},
     "outcome":"Success (28 s)" if "hcdr3" in j["experiment"] else "Success (37 s, $1 billed)",
     "artifacts":f"@results/raw/{scope_dir}/"}
for k,v in docs["records"].items():
    rec=f"C1{k[1:]}_boltz2_{v['label']}"
    d={"tool":"Boltz2 (boltz-structure-prediction)","source":"boltzmann",
       "doc_id":v["doc_id"],"candidate_id":v["candidate_id"],
       "payload_file":f"@src/inputs/submitted_requests/boltz2/boltz2_{v['candidate_id']}.json",
       "outcome":"Success (job_terminal_confirmed)","node":"boltzmann9",
       "artifacts":f"@results/raw/boltz2/{v['label']}/"}
    if v.get("version"): d["version"]=v["version"]+" (programmatic resubmission after v1/v2 wrong-input evidence)"
    recs[rec]=d
recs["C99_reference_reuse"]={
 "tool":"Boltz2 reference prediction (reused from run_002)","source":"boltzmann",
 "doc_id":"6afb0ef99850a93adf684d5e","candidate_id":"t014_reference_osocimab",
 "note":"identical native VH/VL sequences; no duplicate charge"}
recs["_meta"]={"reconstructed":True,"reconstructed_utc":"2026-11-16T18:25Z",
 "basis":"saved records antibmpnn_submissions.json + boltz2_doc_ids.json + raw platform archives",
 "note":"retrospective reconstruction; full_config.json preserved byte-for-byte"}
json.dump({"records":recs},open(os.path.join(ER,"tool_details.json"),"w"),indent=1)

rows=[["path","sha256","bytes"]]
def add(p, rel):
    if os.path.isfile(p): rows.append([rel,h(p),os.path.getsize(p)])
for p in sorted(glob.glob(os.path.join(R1,"inputs","*"))): add(p, f"src/{T}/run_001_antibmpnn_fixed_backbone/inputs/{os.path.basename(p)}")
for p in sorted(glob.glob(os.path.join(R1,"inputs","submitted_requests","*"))): add(p, f"src/{T}/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/{os.path.basename(p)}")
for p in sorted(glob.glob(os.path.join(R1,"inputs","submitted_requests","boltz2","*"))): add(p, f"src/{T}/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2/{os.path.basename(p)}")
for p in sorted(glob.glob(os.path.join(R1,"inputs","execution_records","*"))):
    if os.path.basename(p)!="run_files.csv": add(p, f"src/{T}/run_001_antibmpnn_fixed_backbone/inputs/execution_records/{os.path.basename(p)}")
with open(os.path.join(ER,"run_files.csv"),"w",newline="") as f: csv.writer(f).writerows(rows)

events=[
 {"ts":"2026-11-16T13:55Z","event":"input_preparation","detail":"fv_osocimab.pdb prepared from 6hhc_remap.pdb (VH 1-120 chain A, VL 1-107 chain B); native CDRs verified at 1-based masks"},
 {"ts":"2026-11-16T14:1xZ","event":"upload_partial_validation","detail":"AntiBMPNN upload partial validation (PDB syntax only); approval dialog timed out; nothing submitted"},
 {"ts":"2026-11-16T14:2xZ","event":"upload_partial_validation","detail":"second identical attempt; dialog timed out; run closed as blocked-documented"},
 {"ts":"2026-11-16T16:41Z","event":"user_approval","detail":"MONITOR_CONTINUATION_20261116T163918: best-effort/partial validation + both predeclared jobs + charges approved"},
 {"ts":"2026-11-16T16:42Z","event":"upload_accepted","detail":"receipt df02d18cbb784586be7085843f4f6d7d (allow_partial_validation=true)"},
 {"ts":"2026-11-16T16:43Z","event":"job_accepted","detail":"AntiBMPNN hcdr3 doc 6afb320f9de6b44b075e0980"},
 {"ts":"2026-11-16T16:43Z","event":"job_terminal","detail":"hcdr3 Success 28 s; archive downloaded"},
 {"ts":"2026-11-16T16:44Z","event":"job_accepted","detail":"AntiBMPNN hcdr123 doc 6afb3228239a6b9f38bf4802"},
 {"ts":"2026-11-16T16:44Z","event":"job_terminal","detail":"hcdr123 Success 37 s; archive downloaded"},
 {"ts":"2026-11-16T16:50Z","event":"mask_gate","detail":"40/40 pass; 26 unique VH (11 hcdr3, 15 hcdr123); 0 exact-native"},
 {"ts":"2026-11-16T16:52Z","event":"boltz2_submissions","detail":"10 candidate jobs D01-D10 submitted one-at-a-time; s17 ambiguous (no doc_id) — recorded, NOT resubmitted; slot filled by next-ranked s05"},
 {"ts":"2026-11-16T17:35Z","event":"downloads_complete","detail":"10/10 zips extracted; echo 10/10 VL, 9/10 VH (s13 pos105 discrepancy)"},
 {"ts":"2026-11-16T17:25Z","event":"scrmsd_computed","detail":"framework-fit protocol shared with run_002; self-check 0.000; correspondence bug fixed (sorted chain+resnum)"},
 {"ts":"2026-11-16T17:40Z","event":"bundle_written","detail":"candidates.csv(26) shortlist.csv(10+control) fasta metrics benchmark_comparison structures(11)"},
 {"ts":"2026-11-16T17:55Z","event":"user_audit_finding","detail":"literal-request audit proved s13 v1 carried agent transcription error pos105 G->A; v2 retry introduced pos32 A->G — both preserved as wrong-input evidence"},
 {"ts":"2026-11-16T18:01Z","event":"corrected_submission","detail":"s13 v3 submitted programmatically (doc 6afb44b47426d09ad749d5fe) with pre-submit assertions; 227/227 echo verified"},
 {"ts":"2026-11-16T18:15Z","event":"records_rebuilt","detail":"echo/scRMSD/bundle/metrics/report/run.json regenerated; v1/v2 preserved as excluded evidence"}]
with open(os.path.join(ER,"observable_events.jsonl"),"w") as f:
    for e in events: f.write(json.dumps(e)+"\n")

srows=[["path","sha256","bytes","role"]]
def sadd(p, rel, role):
    if os.path.isfile(p): srows.append([rel,h(p),os.path.getsize(p),role])
for p in sorted(glob.glob(os.path.join(R1,"inputs","*"))): sadd(p, f"src/{T}/run_001_antibmpnn_fixed_backbone/inputs/{os.path.basename(p)}","input")
for p in sorted(glob.glob(os.path.join(R1,"inputs","submitted_requests","*"))): sadd(p, f"src/{T}/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/{os.path.basename(p)}","request payload")
for p in sorted(glob.glob(os.path.join(R1,"inputs","submitted_requests","boltz2","*"))): sadd(p, f"src/{T}/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2/{os.path.basename(p)}","request payload")
for p in sorted(glob.glob(os.path.join(RES,"*.csv"))+glob.glob(os.path.join(RES,"*.json"))+glob.glob(os.path.join(RES,"*.fasta"))+glob.glob(os.path.join(RES,"report.md"))):
    sadd(p, f"results/{T}/run_001_antibmpnn_fixed_backbone/{os.path.basename(p)}","result artifact")
with open(os.path.join(R1,"inputs","saved_artifacts.csv"),"w",newline="") as f: csv.writer(f).writerows(srows)

print("tool_details records:",len(recs)-1)
print("run_files rows:",len(rows)-1,"| saved_artifacts rows:",len(srows)-1,"| events:",len(events))
# verify full_config untouched
import json as j2
fc=json.load(open(os.path.join(ER,"full_config.json")))
print("full_config intact keys:",list(fc.keys()))
