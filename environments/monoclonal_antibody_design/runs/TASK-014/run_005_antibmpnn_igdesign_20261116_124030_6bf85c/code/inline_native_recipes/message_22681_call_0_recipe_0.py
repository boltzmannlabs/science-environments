import json, os, csv, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
SUB=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2")

# 0) confirm no correction already submitted since checkpoint
print("existing payload files:", sorted(os.listdir(SUB)))
docs=json.load(open(os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/execution_records/boltz2_doc_ids.json")))
print("registry records:", list(docs["records"].keys()), "| v2 present:", any("v2" in json.dumps(docs) for _ in [0]))

# 1) read user audit
audit=json.load(open("/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/task14_literal_submission_identity_audit.json"))
print("audit keys:", list(audit.keys()))

# 2) build corrected payload v2 PROGRAMMATICALLY from platform CSV row 13
rows=list(csv.DictReader(open(os.path.join(R1,"raw/hcdr123_scope/antibmpnn_results.csv"))))
vh, vl = rows[12]["heavy_chain"], rows[12]["light_chain"]
payload={"Protein_Sequences":[vh,vl]}
fn=os.path.join(SUB,"boltz2_t014r001_hcdr123_scope_s13_v2.json")
json.dump(payload, open(fn,"w"), indent=1)
h=hashlib.sha256((vh+"|"+vl).encode()).hexdigest()[:16]
print("v2 payload written; sequence_hash:", h)
print("VH[105]:", vh[105], "| VL==reference:", vl=="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK")
# 3) print EXACT strings for copy into submit (from authoritative CSV, not memory)
print("VH_EXACT:")
print(vh)
print("VL_EXACT:")
print(vl)
# corroborate with user audit intended sequence if present
for k in ("intended","intended_vh","payload_intended"):
    if k in audit and isinstance(audit[k],str) and len(audit[k])>100:
        print("audit intended matches CSV VH:", audit[k]==vh)
