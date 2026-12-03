import os, hashlib, json, shutil
T = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
TID = "task_005_gal3bp_glycan_aware_interface_refinement"
S = f"{T}/src/{TID}"
for run in ["gal3bp_w1_ref_complex","gal3bp_w2_cdr_design","gal3bp_w3_candidate_eval","gal3bp_w4_interface_sampling"]:
    for sub in ["code","inputs","logs"]:
        os.makedirs(f"{S}/{run}/{sub}", exist_ok=True)
os.makedirs(f"{T}/configs/{TID}", exist_ok=True)
os.makedirs(f"{T}/results/{TID}/gal3bp_results/structures", exist_ok=True)
os.makedirs(f"{T}/results/{TID}/gal3bp_results/raw", exist_ok=True)

sc = "/home/boltzmann10/.sci/cache/scratch"
# Stage inputs into W1 inputs/
inp = f"{S}/gal3bp_w1_ref_complex/inputs"
for f in ["7kew.pdb","AF-Q08380.pdb","Q08380.fasta","Q08380.xml","bdbv43_vhvl.fasta","vhvl_index_map.tsv","anarci_out"]:
    shutil.copy(f"{sc}/{f}", f"{inp}/{f}")

# Verify sequences and write canonical input JSON for W1
vh = "QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
vl = "EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
fasta = open(f"{sc}/Q08380.fasta").read().split("\n",1)[1].replace("\n","")
full = fasta; mature = full[18:]  # signal peptide 1-18
assert len(full)==585 and len(mature)==567, (len(full),len(mature))
# cross-check VH/VL against staged fasta
staged = open(f"{sc}/bdbv43_vhvl.fasta").read()
assert vh in staged and vl in staged
print("mature construct 19-585, len", len(mature))
print("mature starts", mature[:30]); print("mature ends", mature[-30:])
# glycosites in full numbering -> mature (minus 18)
gly_full = [69,125,192,362,398,551,580]
print("glycosites full:", gly_full, "-> mature:", [g-18 for g in gly_full])
# BACK domain 260-360 full -> mature 242-342
w1 = {"vh": vh, "vl": vl, "antigen_mature_19_585": mature,
      "antigen_full_numbering": "Q08380 1-585; mature = 19-585 (signal 1-18 removed)",
      "glycosites_full": gly_full, "glycosites_mature": [g-18 for g in gly_full],
      "back_domain_full": [260,360], "back_domain_mature": [242,342]}
json.dump(w1, open(f"{inp}/w1_inputs.json","w"), indent=2)
# sha256 manifest of staged inputs
man = {}
for f in sorted(os.listdir(inp)):
    p = f"{inp}/{f}"
    man[f] = hashlib.sha256(open(p,'rb').read()).hexdigest()
json.dump(man, open(f"{inp}/SHA256SUMS.json","w"), indent=2)
print(json.dumps(man, indent=1))