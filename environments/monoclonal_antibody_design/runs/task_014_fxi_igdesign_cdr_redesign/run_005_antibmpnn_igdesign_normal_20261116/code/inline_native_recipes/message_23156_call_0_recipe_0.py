import json, os, csv, hashlib, glob
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
R1r=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R1s,"inputs","execution_records")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()

# 1) registry: correct v2 provenance
docs=json.load(open(os.path.join(ER,"boltz2_doc_ids.json")))
v2=docs["wrong_input_evidence"]["v2"]
v2["raw_preserved"]="results/raw/boltz2/hcdr123_s13_v2_wronginput/ (native PDB retrieved 2026-11-16T18:46Z via programmatic status+download of the already-completed job; identity_evidence.json carries job ID, billing and residue verification)"
v2.pop("note",None)
v2["platform_job_id"]="task-structurepred-boltz2vpzfx"
docs["provenance_note"]={"outputs-2.zip":"workspace outputs-2.zip (mtime 17:54:05Z) is v1's full outputs.zip from the 17:53Z status poll — it predates v2 acceptance (17:54:46Z) and was never v2 output; misattribution corrected 2026-11-16T18:46Z"}
json.dump(docs,open(os.path.join(ER,"boltz2_doc_ids.json"),"w"),indent=1)
print("registry corrected")

# 2) tool_details: v2 record with real evidence
td=json.load(open(os.path.join(ER,"tool_details.json")))
td["records"]["C_wrong_input_v2"]={"tool":"Boltz2 (boltz-structure-prediction)","source":"boltzmann",
 "doc_id":"6afb43617fc9c7f56da829a3","experiment_name":"task014_run001_boltz2_hcdr123_s13_v2",
 "platform_job_id":"task-structurepred-boltz2vpzfx","billing_usd":3,
 "classification":"wrong-input evidence (submitted literal carried pos32 A->G transcription error; model faithfully echoes it)",
 "retrieval":"already-completed job; programmatic status (GET api/result) + fresh signed URL; no new submission or charge",
 "identity_verification":"model VH pos32=G (error), pos105=G; VL byte-identical to reference; see results/raw/boltz2/hcdr123_s13_v2_wronginput/identity_evidence.json",
 "excluded_from_intended_metrics":True}
td["records"]["_meta"]["note"]+=" ; v2 native output retrieved and archived 2026-11-16T18:46Z after provenance correction (outputs-2.zip belongs to v1)"
json.dump(td,open(os.path.join(ER,"tool_details.json"),"w"),indent=1)
print("tool_details updated")

# 3) observable_events + agent log append
with open(os.path.join(ER,"observable_events.jsonl"),"a") as f:
    f.write(json.dumps({"ts":"2026-11-16T18:46Z","event":"provenance_correction","detail":"outputs-2.zip (mtime 17:54:05Z) reattributed to v1 (predates v2 acceptance 17:54:46Z); real v2 output retrieved from already-completed doc 6afb43617fc9c7f56da829a3 via programmatic status+download; identity verified (pos32 G error echoed, pos105 G, VL ref); archived under raw/boltz2/hcdr123_s13_v2_wronginput/; excluded from intended metrics"})+"\n")
with open(os.path.join(R1s,"logs","agent_scientist_log.md"),"a") as f:
    f.write("""
- 18:4x — Final provenance audit (user): workspace outputs-2.zip (mtime 17:54:05Z)
  predates v2 acceptance (17:54:46Z) — it is v1's full outputs.zip, never v2 output.
  Corrected registry/tool_details provenance; retrieved the REAL v2 native PDB from
  the already-completed job doc 6afb43617fc9c7f56da829a3 (platform job
  task-structurepred-boltz2vpzfx, $3 billed at execution; no new submission or
  charge) via programmatic status+download; residue verification: pos32=G (the v2
  transcription error echoed), pos105=G (correct), VL byte-identical. Archived
  under results/raw/boltz2/hcdr123_s13_v2_wronginput/ with identity_evidence.json;
  explicitly excluded from intended-panel metrics. Figure regeneration: right-panel
  title un-clipped; workflow diagram redrawn as two parallel lanes (AntiBMPNN,
  IgDesign) feeding shared selection->Boltz2 evaluation->scRMSD with metrics as
  outputs; run_001 AAR labels corrected to grounded 0.692/0.724 (best of 20).
""")
print("logs appended")

# 4) rebuild metrics.json note via build_bundle (also refreshes csv artifacts deterministically)
