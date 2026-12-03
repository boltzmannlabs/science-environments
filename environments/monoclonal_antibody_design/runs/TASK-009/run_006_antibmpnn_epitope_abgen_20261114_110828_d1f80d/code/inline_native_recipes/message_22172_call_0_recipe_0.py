import zipfile, json
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
zf = zipfile.ZipFile("cand001_pdbs.zip")
lines = zf.read([n for n in zf.namelist() if n.endswith(".pdb")][0]).decode().splitlines()
seq = ""
for ln in lines:
    if ln.startswith("ATOM") and ln[12:16].strip() == "CA" and ln[21] == "B":
        seq += three2one.get(ln[17:20].strip(), "X")
PAYLOADS = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_igdesign_payloads.json"))
exp = [p for p in PAYLOADS if "cand001_boltz2" in p["experiment_data"]["experiment_name"]][0]["experiment_data"]["Protein_Sequences"][1]
print("len got", len(seq), "len exp", len(exp))
diffs = [(i, seq[i], exp[i]) for i in range(min(len(seq), len(exp))) if seq[i] != exp[i]]
print("n diffs:", len(diffs))
print(diffs[:20])
