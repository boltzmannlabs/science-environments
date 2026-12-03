import json, os, sys, urllib.request, zipfile, io
sys.path.insert(0, "/home/boltzmann10/Agent-Scientist")
from plugins.boltzmann import nodeapi_helpers as nah
tok = nah._resolve_token(None)
headers = nah._auth_headers(tok)
body = json.dumps({"experiment_id": "6afb43617fc9c7f56da829a3", "job_name": "Boltz2"}).encode()
req = urllib.request.Request(nah._FETCH_URL, data=body, headers={**headers, "Content-Type": "application/json"}, method="POST")
with urllib.request.urlopen(req, timeout=120) as r:
    res = json.loads(r.read())
print("status:", res.get("status"), "| doc:", res.get("doc_id"))
link = res["OutputData"]["pdb_zip"]["download_link"][0]
billing = res.get("billing")
job_id = billing[0]["job_name"] if billing else "unknown"
amount = billing[0]["amount"] if billing else None
print("job:", job_id, "| billing:", amount)
with urllib.request.urlopen(link, timeout=120) as r:
    data = r.read()
print("zip bytes:", len(data))
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
v2dir=os.path.join(N,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/raw/boltz2/hcdr123_s13_v2_wronginput")
dest=os.path.join(v2dir,"boltz_pdb")
os.makedirs(dest, exist_ok=True)
z=zipfile.ZipFile(io.BytesIO(data)); z.extractall(dest)
pdbs=[n for n in z.namelist() if n.endswith('.pdb')]
print("extracted:", pdbs)
T={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ca={}
for line in open(os.path.join(dest,"boltz_pdb","1_model_0.pdb")):
    if line.startswith("ATOM") and line[12:16].strip()=="CA":
        ca.setdefault(line[21],{})[int(line[22:26])]=T.get(line[17:20].strip(),'X')
mvh="".join(ca['A'][i] for i in sorted(ca['A'])); mvl="".join(ca['B'][i] for i in sorted(ca['B']))
VL="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"
V1_LITERAL="EVQLLESGGGLVQPGGSLRLSCAASGFTFSSYGMDWVRQAPGKGLEWVSGISSSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARDGDYDYYAMDYWGQGTTVTVSS"
ev={"doc_id":"6afb43617fc9c7f56da829a3","experiment_name":"task014_run001_boltz2_hcdr123_s13_v2",
 "platform_job_id":job_id,"billing_usd":amount,
 "retrieved_utc":"2026-11-16T18:45Z","retrieval_method":"programmatic status (api/result) + fresh signed download URL of the already-completed job; no new submission, no new charge",
 "model_vh_pos32":"G (intended A — the v2 transcription error)","model_vh_pos105":"G (correct)",
 "model_vl_matches_reference": mvl==VL,
 "model_vh_equals_v1_submitted_literal": mvh==V1_LITERAL,
 "classification":"wrong-input evidence (model echoes the v2 submitted literal, pos32 G error; excluded from intended-panel metrics)",
 "provenance_correction":"earlier attribution of workspace outputs-2.zip to v2 was wrong: that file's mtime 17:54:05Z predates v2 acceptance 17:54:46Z; it is v1's full outputs.zip (downloaded at 17:53Z poll). outputs-2.zip remains untouched in the workspace, correctly attributable to v1."}
json.dump(ev,open(os.path.join(v2dir,"identity_evidence.json"),"w"),indent=1)
print("pos32:",mvh[32],"pos105:",mvh[105],"| VL==ref:",mvl==VL,"| model==v1 literal:",mvh==V1_LITERAL)
print("identity_evidence.json written")
