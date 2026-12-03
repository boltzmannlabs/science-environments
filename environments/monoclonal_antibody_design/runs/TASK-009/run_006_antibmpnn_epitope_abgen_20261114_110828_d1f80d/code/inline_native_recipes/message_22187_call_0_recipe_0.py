import zipfile, json, os
PAYLOADS = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_igdesign_payloads.json"))
SUBMITTED = {"cand001": "6afb36537fc9c7f56da826c9", "cand019": "6afb369d7426d09ad749d1d1",
             "cand067": "6afb36addc1d60e5b460113a", "cand016": "6afb36d975ff2e0d02e6eb96"}
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
REF_VH = "EVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
report = {}
for cand in SUBMITTED:
    for z in (f"{cand}_outputs.zip", f"{cand}_pdbs.zip"):
        assert zipfile.ZipFile(z).testzip() is None, f"{cand} {z} CRC FAIL"
    zf = zipfile.ZipFile(f"{cand}_pdbs.zip")
    lines = zf.read([n for n in zf.namelist() if n.endswith(".pdb")][0]).decode().splitlines()
    seqs = {}
    for ln in lines:
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], "")
            seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    exp = [p for p in PAYLOADS if p["experiment_data"]["experiment_name"].endswith(f"{cand}_boltz2")][0]["experiment_data"]["Protein_Sequences"]
    tre, scfv = exp
    got = sorted(seqs.values(), key=len)
    diffs = [(i, got[1][i], scfv[i]) for i in range(245) if got[1][i] != scfv[i]]
    in_mask = all((i-2) in set(list(range(25,33))+list(range(50,58))+list(range(96,110))) for i,_,_ in diffs)
    report[cand] = {"doc": SUBMITTED[cand], "TREM2_match": got[0] == tre,
                    "n_scfv_diffs_vs_design": len(diffs), "diffs": diffs,
                    "diffs_all_within_H_CDR_mask": in_mask}
    print(cand, "CRC-OK  TREM2:", got[0]==tre, " scFv diffs:", diffs or "none")
    os.makedirs(f"../structures/{cand}", exist_ok=True)
    open(f"../structures/{cand}/{cand}_scFv_TREM2_boltz2.pdb", "w").write("\n".join(lines) + "\n")
json.dump(report, open("sequence_verification.json", "w"), indent=1)
print("structures extracted; verification written")
