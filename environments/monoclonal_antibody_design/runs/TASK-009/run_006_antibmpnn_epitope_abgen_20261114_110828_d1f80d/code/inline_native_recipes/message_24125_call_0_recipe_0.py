import csv, json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
# PRIMARY sources: run_001 bundle-of-record FASTA (reference sequence) + the actual input PDBs
fa = {}
for l in open(B/"results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
    if l.startswith(">"): cur = l[1:].split()[0]; fa[cur] = ""
    else: fa[cur] += l.strip()
ref_key = [k for k in fa if "reference" in k.lower()]
print("reference entries in bundle FASTA:", ref_key)
REF_SCFV = fa[ref_key[0]] if ref_key else None
print("ref scFv len:", len(REF_SCFV) if REF_SCFV else None)
# derive REF H(121)/L(107) from the actual ORIGINAL input PDB bytes (run_002 inputs)
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open(B/"src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],[]).append(AA[ln[17:20].strip()])
REF_H123 = "".join(seqs["H"]); REF_L107 = "".join(seqs["L"])
print("H123 len", len(REF_H123), "| L107 len", len(REF_L107), "| L C-term:", REF_L107[-10:])
# cross-check: bundle reference scFv == H123 + linker + L107?
LINK="GGGGSGGGGSGGGGS"
if REF_SCFV:
    print("bundle == H123+link+L107:", REF_SCFV == REF_H123 + LINK + REF_L107, "| starts SM:", REF_SCFV.startswith("SM"))
REF_H = REF_H123[2:]  # platform 121 space
MASK_H = set(range(26,34))|set(range(51,59))|set(range(97,111))  # contract 123-frame minus 2
MASK_L = set(range(27,33))|set(range(50,53))|set(range(89,98))
out = {}
for i in range(4):
    d = B/f"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample{i:03d}"
    rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
    mets = list(csv.DictReader(open(d/"antibmpnn_generation_metrics.csv")))
    gated = []
    for j,(r,m) in enumerate(zip(rows,mets),1):
        vh, vl = r["heavy_chain"], r["light_chain"]
        dH = [(p, REF_H[p-1], vh[p-1]) for p in range(1,122) if REF_H[p-1] != vh[p-1]]
        dL = [(p, REF_L107[p-1], vl[p-1]) for p in range(1,108) if REF_L107[p-1] != vl[p-1]]
        g1 = all(p in MASK_H for p,_,_ in dH) and all(p in MASK_L for p,_,_ in dL)
        g2 = not any(b=="C" for _,_,b in dH+dL)
        g3 = len(vh)==121 and len(vl)==107
        gated.append(dict(cand=j, g1=g1, g2=g2, g3=g3, pass_=g1 and g2 and g3,
                          n_mut=len(dH)+len(dL), score=float(m["score"]),
                          seq_recovery=float(m["seq_recovery"]), vh=vh, vl=vl))
    npass = sum(g["pass_"] for g in gated)
    top = sorted([g for g in gated if g["pass_"]], key=lambda g: -g["score"])
    out[i] = dict(ref_source="run_002 input PDB bytes (H123/L107); platform space H121=H123[2:]",
                  n_pass=npass, top=[{k:g[k] for k in ("cand","score","seq_recovery","n_mut")} for g in top[:8]])
    print(f"sample {i}: {npass}/40 pass; top:", [(g['cand'], round(g['score'],2)) for g in top[:6]])
(B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/panel_gates.json").write_text(json.dumps(out, indent=1))
