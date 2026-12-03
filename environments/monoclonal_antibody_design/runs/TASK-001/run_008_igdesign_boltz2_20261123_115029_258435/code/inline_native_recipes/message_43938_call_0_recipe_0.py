import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
RUN = R/"run_002_igdesign_codesign"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# Build candidate_structure_index_v2.json (S5_v2 output slot 1) and raw/boltz2_candidates/index_v2.json (slot 2)
cands = json.load(open(RUN/"inputs/candidates_verified.json"))
index = {"lane": "local boltz2 trimer (EV-0-qualified), identical YAML msa:empty, seed 20261123, recycling 3, sampling 200, diffusion_samples 1",
         "reference": {"pdb": "raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/reference_trimer_model_0.pdb",
                        "sha256": sha(RUN/"raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/reference_trimer_model_0.pdb")},
         "candidates": {}}
raw_index = {"progress_receipts": {}}
prog = (RUN/"raw/boltz2_candidates/progress.txt").read_text().strip().splitlines()
for line in prog:
    raw_index["progress_receipts"][line.split(" ")[0]] = line.split(" ")[-1]
for c in cands["candidates"]:
    cid = c["candidate_id"]
    d = RUN/f"raw/boltz2_candidates/{cid}/boltz_results_{cid}/predictions/{cid}"
    pdb = d/f"{cid}_model_0.pdb"; conf = d/f"confidence_{cid}_model_0.json"
    assert pdb.is_file() and conf.is_file(), cid
    index["candidates"][cid] = {"pdb": str(pdb.relative_to(RUN)), "sha256": sha(pdb),
                                 "confidence_json": str(conf.relative_to(RUN))}
json.dump(index, open(RUN/"inputs/candidate_structure_index_v2.json","w"), indent=2)
json.dump(raw_index, open(RUN/"raw/boltz2_candidates/index_v2.json","w"), indent=2)
print("index_v2 written:", len(index["candidates"]), "candidates; progress receipts:", len(raw_index["progress_receipts"]))

ev = {"outcome": "success",
 "summary": f"S5_v2 EV-1: Boltz2 trimer predictions for the 8 verified candidates completed under the shared GPU lock in the EV-0-qualified local lane, identical input format/flags/seed as the reference gate run (YAML msa:empty, boltz2_conf ckpt, recycling 3, sampling 200, diffusion_samples 1, seed 20261123). All 8 candidate predictions returned three-chain structures (C 607 / H 120 / L 107) with confidence/plddt/pae/pde artifacts. Progress receipts recorded per candidate in raw/boltz2_candidates/progress.txt ({'; '.join(prog[:3])} ...).",
 "artifacts": [
  {"path": "run_002_igdesign_codesign/inputs/candidate_structure_index_v2.json", "sha256": sha(RUN/"inputs/candidate_structure_index_v2.json")},
  {"path": "run_002_igdesign_codesign/raw/boltz2_candidates/index_v2.json", "sha256": sha(RUN/"raw/boltz2_candidates/index_v2.json")},
  {"path": "run_002_igdesign_codesign/raw/boltz2_candidates/progress.txt", "sha256": sha(RUN/"raw/boltz2_candidates/progress.txt")},
  *[{"path": str((RUN/f"raw/boltz2_candidates/{c['candidate_id']}/boltz_results_{c['candidate_id']}/predictions/{c['candidate_id']}/{c['candidate_id']}_model_0.pdb").relative_to(RUN)),
     "sha256": sha(RUN/f"raw/boltz2_candidates/{c['candidate_id']}/boltz_results_{c['candidate_id']}/predictions/{c['candidate_id']}/{c['candidate_id']}_model_0.pdb")} for c in cands["candidates"]],
 ],
 "endpoints": []}
json.dump(ev, open(R/"S5_evidence.json","w"), indent=2)
print("S5 evidence written with", len(ev["artifacts"]), "artifacts")
