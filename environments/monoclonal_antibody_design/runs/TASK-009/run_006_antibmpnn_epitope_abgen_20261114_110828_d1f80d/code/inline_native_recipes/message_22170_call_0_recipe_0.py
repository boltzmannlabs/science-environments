import zipfile, json, os

PAYLOADS = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_igdesign_payloads.json"))
SUBMITTED = {"cand001": "6afb36537fc9c7f56da826c9", "cand019": "6afb369d7426d09ad749d1d1",
             "cand067": "6afb36addc1d60e5b460113a", "cand016": "6afb36d975ff2e0d02e6eb96"}
VOID = ["6afb361edc1d60e5b4601119", "6afb36c5ef7b50fcff15bdfd"]  # scrambled/copy-error, do not use

three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

for cand in SUBMITTED:
    # CRC check both zips
    for z in (f"{cand}_outputs.zip", f"{cand}_pdbs.zip"):
        zf = zipfile.ZipFile(z)
        bad = zf.testzip()
        assert bad is None, f"{cand} {z} CRC FAIL at {bad}"
    # extract PDB and read chain sequences
    zf = zipfile.ZipFile(f"{cand}_pdbs.zip")
    pdbnames = [n for n in zf.namelist() if n.endswith(".pdb")]
    assert len(pdbnames) == 1, pdbnames
    lines = zf.read(pdbnames[0]).decode().splitlines()
    seqs = {}
    for ln in lines:
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], "")
            seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    # submitted payload sequences
    exp = [p for p in PAYLOADS if p["experiment_data"]["experiment_name"].endswith(f"{cand}_boltz2")][0]["experiment_data"]["Protein_Sequences"]
    tre, scfv = exp
    # chains sorted by length: TREM2 126, scFv 245
    got = sorted(seqs.values(), key=len)
    m1 = got[0] == tre
    m2 = got[1] == scfv
    print(cand, SUBMITTED[cand], "chains:", {c: len(s) for c, s in seqs.items()},
          "TREM2_match:", m1, "scFv_match:", m2)
    assert m1 and m2, f"{cand} sequence mismatch!"
    # save structure
    os.makedirs(f"/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_002_igdesign_local/structures/{cand}", exist_ok=True)
    open(f"/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_002_igdesign_local/structures/{cand}/{cand}_scFv_TREM2_boltz2.pdb", "w").write("\n".join(lines) + "\n")
print("ALL 4: CRC OK, sequences verified; structures extracted")
print("void docs (not used):", VOID)
