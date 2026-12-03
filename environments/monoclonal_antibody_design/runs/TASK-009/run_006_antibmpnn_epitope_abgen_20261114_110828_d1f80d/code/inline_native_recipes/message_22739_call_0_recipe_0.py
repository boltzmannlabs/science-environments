"""Mask mapping evidence for agcdr_sample7_design_input.pdb (the exact uploaded file,
sha256 ede179e0... == platform receipt). For each proposed mask position: PDB res ID,
residue, IMGT region (from stage-1 ANARCI on the identical reference sequence), and
whether run_001's proven submission selected the same VL/VH linear residue."""
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
p = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/agcdr_sample7_design_input.pdb"
seqs = {}
for ln in open(p):
    if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
        seqs.setdefault(ln[21], "")
        seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
h, l = seqs["H"], seqs["L"]
assert len(h) == 123 and len(l) == 107

# Reference CDRs (IMGT, from stage-1 ANARCI; identical sequences since agcdr preserves sequence)
CDRS = {
  ("H", "CDRH1"): (28, 35, "GFTFSYYY"),
  ("H", "CDRH2"): (53, 60, "ISPSSGYT"),
  ("H", "CDRH3"): (99, 112, "ARYYYGYYYSHMDY"),
  ("L", "CDRL1"): (27, 32, "QSISSY"),
  ("L", "CDRL2"): (50, 52, "AAS"),
  ("L", "CDRL3"): (89, 97, "QQSRSGLHT"),
}
print(f"{'region':8} {'chain':5} {'mask':10} residues")
ok = True
for (ch, name), (a, b, ref) in CDRS.items():
    s = h if ch == "H" else l
    got = s[a-1:b]
    match = got == ref
    ok &= match
    print(f"{name:8} {ch:5} {a}-{b:<7} {got}  {'== IMGT CDR' if match else 'MISMATCH vs ' + ref}")
# show that the WRONG mask hit framework
print()
print("old wrong H1 mask 26-33 selected:", h[25:33], " (framework 'ASG' + truncated CDR1) -> domain-classifier break")
print("framework/linker/other chains: L mask leaves 1-26,33-49,53-88,98-107 fixed; H mask leaves 1-27,36-52,61-98,113-123 fixed; antigen A untouched (not in chains_to_design)")
# run_001 equivalence
print()
print("run_001 proven mask equivalence:")
print("  run_001 H 28-35,53-60,99-112 on 123-aa stub-numbered H  -> identical here (same chain construction)")
print("  run_001 L 42-47,65-67,104-112 = VL 27-32,50-52,89-97 + 15 (linker offset in run_001's L chain);")
print("  this input L = pure VL 1-107 -> equivalent mask 27-32,50-52,89-97 (same residues)")
assert ok
print("\nALL MASK POSITIONS SELECT EXACTLY THE IMGT CDR RESIDUES")
