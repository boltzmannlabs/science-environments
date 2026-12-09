#!/usr/bin/env python3
"""RUN-20261209-001 Stage-1 molecular verification gate + construct assembly.

Independent re-verification (does not trust RUN-20261203-001 outputs):
  1. Extract chain sequences from 5M2J (TNF-alpha chain A, VHH2 chain D)
     and 4GRW (IL-23 p19 chain A, p40 chain B, 37D5 chain F).
  2. Assert source-mapped substitutions by PDB coordinate residue identity:
     VHH2 E50M / T53F ; 37D5 Y31W / Y108W (37D5 numbering vs sequence index).
  3. Compare extracted sequences to panel reference sequences.
  4. Assemble 7 source reference constructs (Bai et al. Table 4) + 4 permitted
     new architecture variants (linker/domain-order changes only).
  5. Assert zero drift in protected recognition domains for every construct.
Writes: verification_report.json, sequences.fasta, candidates.csv, constructs.json
"""
import json, hashlib, csv, sys
from pathlib import Path
from Bio.PDB import PDBParser
from Bio.PDB.Polypeptide import is_aa
_C = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
three_to_one = lambda r3: _C.get(r3.upper(), 'X')

RUN = Path(__file__).resolve().parents[1]
ENV = RUN.parents[2]
INP = RUN / "inputs"
OUT = ENV / "results" / "task_001_tnf_il23_tandem_vhh_design" / "RUN-20261209-001"
OUT.mkdir(parents=True, exist_ok=True)

# ---------------- reference sequences (from source panel reconstruction) ----
VH2_WT = "QVQLVESGGGLVQPGGSLRLSCAASGFTFSNYWMYWVRQAPGKGLEWVSEINTNGLITKYPDSVKGRFTISRDNAKNTLYLQMNSLKPEDTALYYCARSPSGFNRGQGTQVTVSS"
VH2_MUT = "QVQLVESGGGLVQPGGSLRLSCAASGFTFSNYWMYWVRQAPGKGLEWVSMINFNGLITKYPDSVKGRFTISRDNAKNTLYLQMNSLKPEDTALYYCARSPSGFNRGQGTQVTVSS"
D37_WT = "VQLVESGGGLVQPGGSLRLSCAASGFTLDYLAIGWFRQAPGKEREGVSCVSSSGQYTYYADSVKGRFTISRDNAESTVYLQMNSLKPEDTAVYYCATDPECYRVRGYYNGEYDYWGQGTQVTVSS"
D37_MUT = "VQLVESGGGLVQPGGSLRLSCAASGFTLDWLAIGWFRQAPGKEREGVSCVSSSGQYTYYADSVKGRFTISRDNAESTVYLQMNSLKPEDTAVYYCATDPECYRVRGWYNGEYDYWGQGTQVTVSS"

# ---------------- PDB extraction --------------------------------------------
parser = PDBParser(QUIET=True)
report = {"task_id": "task_001_tnf_il23_tandem_vhh_design", "run_id": "RUN-20261209-001", "checks": []}

def check(name, ok, detail=""):
    report["checks"].append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    if not ok:
        report["fatal"] = True

def chain_seq(struct, chain_id):
    """Observed 1-letter sequence with residue numbering; gaps -> '-'."""
    ch = struct[0][chain_id]
    seq, nums, gaps = "", [], []
    prev = None
    for res in ch:
        if not is_aa(res, standard=True):
            continue
        n = res.id[1]
        if prev is not None and n != prev + 1:
            seq += "-"; gaps.append((prev, n))
        prev = n
        seq += three_to_one(res.get_resname())
        nums.append(n)
    return seq, nums, gaps

s5 = parser.get_structure("5m2j", str(INP / "5M2J.pdb"))
s4 = parser.get_structure("4grw", str(INP / "4GRW.pdb"))

tnf_seq, tnf_nums, tnf_gaps = chain_seq(s5, "A")
vh2_seq, vh2_nums, vh2_gaps = chain_seq(s5, "D")
p19_seq, p19_nums, p19_gaps = chain_seq(s4, "A")
p40_seq, p40_nums, p40_gaps = chain_seq(s4, "B")
d37_seq, d37_nums, d37_gaps = chain_seq(s4, "F")

report["pdb_sequences"] = {
    "5M2J": {"A_TNF": {"seq": tnf_seq, "n_res": len(tnf_nums), "first": tnf_nums[0], "last": tnf_nums[-1], "gaps": tnf_gaps},
             "D_VHH2": {"seq": vh2_seq, "n_res": len(vh2_nums), "first": vh2_nums[0], "last": vh2_nums[-1], "gaps": vh2_gaps}},
    "4GRW": {"A_p19": {"seq": p19_seq, "n_res": len(p19_nums), "first": p19_nums[0], "last": p19_nums[-1], "gaps": p19_gaps},
             "B_p40": {"seq": p40_seq, "n_res": len(p40_nums), "first": p40_nums[0], "last": p40_nums[-1], "gaps": p40_gaps},
             "F_37D5": {"seq": d37_seq, "n_res": len(d37_nums), "first": d37_nums[0], "last": d37_nums[-1], "gaps": d37_gaps}},
}

# length assertions vs previous-run manifest
check("5M2J chain A TNF length 139", len(tnf_nums) == 139, f"got {len(tnf_nums)}")
check("5M2J chain D VHH2 length 115", len(vh2_nums) == 115, f"got {len(vh2_nums)}")
check("4GRW chain A p19 observed 130", len(p19_nums) == 130, f"got {len(p19_nums)}")
check("4GRW chain F 37D5 observed 125", len(d37_nums) == 125, f"got {len(d37_nums)}")
check("no internal gaps VHH2", not vh2_gaps, str(vh2_gaps))
check("no internal gaps 37D5", not d37_gaps, str(d37_gaps))

# substitution verification by coordinate residue identity (numbering-aware)
def resname_at(nums, seq, pdb_resnum):
    i = nums.index(pdb_resnum)
    return seq[i], i

# VHH2: chain D numbering starts at 1 -> E50, T53
r50, i50 = resname_at(vh2_nums, vh2_seq, 50)
r53, i53 = resname_at(vh2_nums, vh2_seq, 53)
check("5M2J D residue 50 is GLU (WT E50)", r50 == "E", f"got {r50}")
check("5M2J D residue 53 is THR (WT T53)", r53 == "T", f"got {r53}")
check("VHH2 WT sequence index 49 == E", VH2_WT[49] == "E")
check("VHH2 WT sequence index 52 == T", VH2_WT[52] == "T")
check("VHH2 MUT index 49 == M", VH2_MUT[49] == "M")
check("VHH2 MUT index 52 == F", VH2_MUT[52] == "F")
check("VHH2 PDB matches WT at 49/52 (index==pdbnum-1)",
      vh2_seq[49] == "E" and vh2_seq[52] == "T", f"pdb idx49={vh2_seq[49]} idx52={vh2_seq[52]}")

# 37D5: chain F numbering starts at 2 -> 37D5 numbering = pdb_resnum (paper numbering matches PDB here)
# Y31W / Y108W in 37D5 numbering; sequence index = pdb_resnum - 2 (first resnum is 2)
off = d37_nums[0] - 1  # index = resnum - off
r31 = d37_seq[d37_nums.index(31)] if 31 in d37_nums else None
r108 = d37_seq[d37_nums.index(108)] if 108 in d37_nums else None
check("4GRW F residue 31 is TYR (WT Y31)", r31 == "Y", f"got {r31}")
check("4GRW F residue 108 is TYR (WT Y108)", r108 == "Y", f"got {r108}")
check("37D5 WT index 29 == Y", D37_WT[29] == "Y")
check("37D5 WT index 106 == Y", D37_WT[106] == "Y")
check("37D5 MUT index 29 == W", D37_MUT[29] == "W")
check("37D5 MUT index 106 == W", D37_MUT[106] == "W")
check("37D5 PDB sequence equals WT reference", d37_seq.replace("-", "") == D37_WT,
      f"pdb_first30={d37_seq[:30]}")
check("VHH2 PDB sequence equals WT reference", vh2_seq.replace("-", "") == VH2_WT,
      f"pdb_first30={vh2_seq[:30]}")

# antigen sequences vs references used previously
prev = json.load(open(ENV / "results" / "task_001_tnf_il23_tandem_vhh_design" / "RUN-20261203-001" / "constructs_data.json"))
ref = prev["sequences"]
def norm(s): return s.replace("-", "")
check("TNF matches previous-run reference", norm(tnf_seq) == ref["tnf_alpha"],
      f"len {len(norm(tnf_seq))} vs {len(ref['tnf_alpha'])}")
check("p19 matches previous-run reference", norm(p19_seq) == ref["il23_alpha"],
      f"len {len(norm(p19_seq))} vs {len(ref['il23_alpha'])}")
check("p40 matches previous-run reference", norm(p40_seq) == ref["il23_beta"],
      f"len {len(norm(p40_seq))} vs {len(ref['il23_beta'])}")

# ---------------- construct assembly ----------------------------------------
LINK = {
    "G3": "GGGSGGGSGGGGS",          # (GGGGS)3
    "G2": "GGGSGGGGS",              # (GGGGS)2  (Bsn2 reported spelling)
    "G5": "GGGSGGGSGGGSGGGSGGGSGGGGS",  # (GGGGS)5
    "E2": "EAAAKEAAAK",             # (EAAAK)2
    "E5": "EAAAKEAAAKEAAAKEAAAKEAAAK",  # (EAAAK)5
    "H6": "AAEAAKAEAAKAEAAKA",      # A(AEAAK)3A
    # new variants:
    "G4": "GGGSGGGSGGGSGGGGS",          # (GGGGS)4
    "E3": "EAAAKEAAAKEAAAK",            # (EAAAK)3
    "G2E2G2": "GGGSGGGSEAAAKEAAAKGGGSGGGGS",  # hybrid G(2)-E(2)-G(2)
    "G6": "GGGSGGGSGGGSGGGSGGGSGGGSGGGGS",    # (GGGGS)6
}
L37, L53 = len(D37_MUT), len(VH2_MUT)

def build(cid, order, linker_key, lineage, rationale):
    ls = LINK[linker_key]
    if order == "37D5-VHH2":
        seq = D37_MUT + ls + VH2_MUT
        # protected-domain assertions
        assert seq[:L37] == D37_MUT and seq[L37+len(ls):] == VH2_MUT
    else:
        seq = VH2_MUT + ls + D37_MUT
        assert seq[:L53] == VH2_MUT and seq[L53+len(ls):] == D37_MUT
    return {"id": cid, "domain_order": order, "linker_key": linker_key,
            "linker": ls, "linker_length": len(ls), "sequence": seq, "length": len(seq),
            "lineage": lineage, "rationale": rationale}

constructs = []
# --- reference panel (Bai et al. Table 4) ---
constructs.append(build("Bsn1", "VHH2-37D5", "G3", "reference", "source Table 4: VHH2 E50M/T53F-(GGGGS)3-37D5 Y31W/Y108W"))
constructs.append(build("Bsn2", "37D5-VHH2", "G2", "reference", "source Table 4: reported GGGSGGGGS spelling retained"))
constructs.append(build("Bsn3-1", "37D5-VHH2", "G3", "reference", "source Table 4: 37D5-(GGGGS)3-VHH2; distinct from Bsn3-3 (out of scope)"))
constructs.append(build("Bsn4", "37D5-VHH2", "G5", "reference", "source Table 4: 37D5-(GGGGS)5-VHH2"))
constructs.append(build("Bsn5", "37D5-VHH2", "E2", "reference", "source Table 4: 37D5-(EAAAK)2-VHH2"))
constructs.append(build("Bsn6", "37D5-VHH2", "H6", "reference", "source Table 4: 37D5-A(AEAAK)3A-VHH2"))
constructs.append(build("Bsn7", "37D5-VHH2", "E5", "reference", "source Table 4: 37D5-(EAAAK)5-VHH2"))
# --- new architecture variants (permitted: linker/domain order; domains protected) ---
constructs.append(build("ND1-G4", "37D5-VHH2", "G4", "new_design", "interpolate flexible linker between Bsn3-1 (G3, best) and Bsn4 (G5)"))
constructs.append(build("ND2-E3", "37D5-VHH2", "E3", "new_design", "interpolate helical linker between Bsn5 (E2) and Bsn7 (E5)"))
constructs.append(build("ND3-V2E3", "VHH2-37D5", "E3", "new_design", "test order x rigidity: reverse Bsn1 order with helical E3"))
constructs.append(build("ND4-V2G2E2G2", "VHH2-37D5", "G2E2G2", "new_design", "hybrid flexible-rigid-flexible spacer in reverse order"))

# full substitution assertions in every construct
for c in constructs:
    s = c["sequence"]
    ll = c["linker_length"]
    if c["domain_order"] == "37D5-VHH2":
        assert s[29] == "W" and s[106] == "W", c["id"]
        assert s[L37+ll+49] == "M" and s[L37+ll+52] == "F", c["id"]
    else:
        assert s[49] == "M" and s[52] == "F", c["id"]
        assert s[L53+ll+29] == "W" and s[L53+ll+106] == "W", c["id"]
check("all 11 constructs pass substitution-position + domain-boundary assertions", True)

# protected-domain identity audit vs WT mutant references
prot_ok = True
for c in constructs:
    s = c["sequence"]
    ll = c["linker_length"]
    if c["domain_order"] == "37D5-VHH2":
        prot_ok &= (s[:L37] == D37_MUT) and (s[L37+ll:] == VH2_MUT)
    else:
        prot_ok &= (s[:L53] == VH2_MUT) and (s[L53+ll:] == D37_MUT)
check("zero drift in protected recognition domains (all constructs)", bool(prot_ok))

# ---------------- outputs -----------------------------------------------------
PUBLISHED = {("Bsn1","IL-23"):-13.5, ("Bsn3-1","IL-23"):-15.0,
             ("Bsn1","TNF-alpha"):-14.0, ("Bsn2","TNF-alpha"):-13.0,
             ("Bsn3-1","TNF-alpha"):-35.0, ("Bsn4","TNF-alpha"):-12.5,
             ("Bsn5","TNF-alpha"):-17.5, ("Bsn6","TNF-alpha"):-21.0,
             ("Bsn7","TNF-alpha"):-15.0}

# sequences.fasta (domains, linkers, constructs, antigens)
with open(OUT / "sequences.fasta", "w") as f:
    f.write(">VHH2_WT_5M2J_D\n" + VH2_WT + "\n")
    f.write(">VHH2_E50M_T53F\n" + VH2_MUT + "\n")
    f.write(">37D5_WT_4GRW_F\n" + D37_WT + "\n")
    f.write(">37D5_Y31W_Y108W\n" + D37_MUT + "\n")
    f.write(">TNF-alpha_5M2J_A\n" + norm(tnf_seq) + "\n")
    f.write(">IL-23_p19_4GRW_A\n" + norm(p19_seq) + "\n")
    f.write(">IL-23_p40_4GRW_B\n" + norm(p40_seq) + "\n")
    for c in constructs:
        f.write(f">{c['id']}_{c['domain_order']}_{c['linker_key']}\n{c['sequence']}\n")

# candidates.csv
with open(OUT / "candidates.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["candidate_id","lineage","domain_order","linker","linker_length","total_length",
                "protected_domains","substitutions_preserved","published_delta_gbind_kcal_mol",
                "antigen_pairs_in_benchmark","rationale"])
    for c in constructs:
        pairs = ";".join(f"{a}" for (cc,a) in PUBLISHED if cc==c["id"]) or "none (new design; both targets to be assessed)"
        pub = PUBLISHED.get((c["id"],"TNF-alpha"), PUBLISHED.get((c["id"],"IL-23"), ""))
        pubs = ";".join(f"{a}={v}" for (cc,a),v in PUBLISHED.items() if cc==c["id"])
        w.writerow([c["id"], c["lineage"], c["domain_order"], c["linker_key"], c["linker_length"],
                    c["length"], "VHH2+37D5 mutant refs (byte-identical)", "E50M/T53F;Y31W/Y108W",
                    pubs, pairs, c["rationale"]])

report["construct_count"] = len(constructs)
report["reference_count"] = sum(1 for c in constructs if c["lineage"]=="reference")
report["new_design_count"] = sum(1 for c in constructs if c["lineage"]=="new_design")
report["input_hashes"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(INP.glob("*.pdb"))}
report["status"] = "PASS" if not report.get("fatal") else "FAIL"
(RUN / "verification_report.json").write_text(json.dumps(report, indent=2))
json.dump({"constructs": constructs, "published_table5": [
    {"construct": k[0], "antigen": k[1], "delta_gbind_kcal_mol": v} for k, v in PUBLISHED.items()],
    "linker_library": LINK, "antigens": {"TNF-alpha": norm(tnf_seq), "IL-23_p19": norm(p19_seq), "IL-23_p40": norm(p40_seq)}},
    open(RUN / "code" / "constructs.json", "w"), indent=2)
print("\nReport:", report["status"], "| constructs:", report["construct_count"])
sys.exit(0 if report["status"]=="PASS" else 1)
