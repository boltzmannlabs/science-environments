import csv, hashlib, json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open(B/"src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],[]).append(AA[ln[17:20].strip()])
H123, L107 = "".join(seqs["H"]), "".join(seqs["L"])
fa={}
for l in open(B/"results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
    if l.startswith(">"): cur=l[1:].split()[0]; fa[cur]=""
    else: fa[cur]+=l.strip()
REF245 = fa["reference_golden-gecko-stone"]
assert REF245 == H123 + "GGGGSGGGGSGGGGS" + L107 and REF245.startswith("SM") and len(REF245)==245
MASK_H = set(range(26,34))|set(range(51,59))|set(range(97,111)); MASK_L = set(range(27,33))|set(range(50,53))|set(range(89,98))
sel = json.loads((B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/top_per_backbone.json").read_text())["selected"]
for name, s in sel.items():
    # re-load the candidate row DIRECTLY from the panel CSV (primary), compare to stored
    d = B/f"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample{s['sample']:03d}"
    rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
    row = rows[s["cand"]-1]
    vh, vl = row["heavy_chain"], row["light_chain"]
    assert len(vh)==121 and len(vl)==107
    dH=[p for p in range(1,122) if H123[p+1]!=vh[p-1]]   # H123[p+1] = platform pos p (skip SM)
    dL=[p for p in range(1,108) if L107[p-1]!=vl[p-1]]
    assert all(p in MASK_H for p in dH), (name, [p for p in dH if p not in MASK_H])
    assert all(p in MASK_L for p in dL), (name, [p for p in dL if p not in MASK_L])
    assert not any(vh[p-1]=="C" for p in dH if H123[p+1]!="C"), name+" new H cys"
    assert not any(vl[p-1]=="C" for p in dL if L107[p-1]!="C"), name+" new L cys"
    # fixed-position byte identity
    fixedH = [p for p in range(1,122) if p not in MASK_H]
    fixedL = [p for p in range(1,108) if p not in MASK_L]
    assert all(vh[p-1]==H123[p+1] for p in fixedH)
    assert all(vl[p-1]==L107[p-1] for p in fixedL)
    scfv = "SM" + vh + "GGGGSGGGGSGGGGS" + vl
    assert scfv == s["scfv_245"] and len(s) is not None
    assert scfv.count("SM") >= 1 and hashlib.sha256(scfv.encode()).hexdigest() == s["scfv_sha256"]
    print(f"{name}: CSV-row==stored | fixed identity OK | muts H{len(dH)}/L{len(dL)} in-mask, no new Cys | scFv 245 OK")
print("ALL CANDIDATE VALIDATIONS PASS (references from unmodified run_002 input bytes; FASTA cross-check OK)")
