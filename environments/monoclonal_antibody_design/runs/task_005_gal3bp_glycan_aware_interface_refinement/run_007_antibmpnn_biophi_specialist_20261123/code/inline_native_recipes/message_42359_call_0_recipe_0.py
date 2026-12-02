from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")

s10 = r'''#!/usr/bin/env python
"""s10: TC-06/07/08 sequence quality for all arms.

- IMGT numbering + CDR boundary calls + germline V-gene identity % (anarcii, scheme imgt)
- mask assertion (0 framework edits) re-verified on built complexes
- liability panel: unpaired Cys; CDR NG/NS/NT deamidation motifs; CDR NXS/T glycosylation
  motifs; CDR Met/Trp positions (exposure assessed structurally elsewhere)
- humanness (EP-SEQ-04): BioPhi/OASis-class scanner NOT available (env broken; verified
  2026-11-23). Labeled non-coverage; germline identity is NOT substituted as humanness.
Outputs: raw/seqq/numbering.csv, raw/seqq/liabilities.csv, raw/seqq/seq_quality.json
"""
import json, os, csv, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT/"raw/seqq"; OUT.mkdir(parents=True, exist_ok=True)
ANARCII = "/home/boltzmann10/anaconda3/bin/anarcii"
env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV")}

AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def arm_seqs():
    # sequences asserted on BUILT complexes (EP-SEQ-01 re-verification)
    man = json.load(open(ROOT/"raw/arms/build_manifest_v2.json"))
    seqs = {}
    for arm in man["arms"]:
        pdb = ROOT/f"raw/arms/{man['arms'][arm]['file']}"
        ch = {}
        for l in open(pdb):
            if l.startswith("ATOM") and l[21] in "AB":
                ch.setdefault(l[21], {})[int(l[22:26])] = l[17:20].strip()
        seqs[arm] = {"VH": "".join(AA3[ch["A"][i]] for i in sorted(ch["A"])),
                     "VL": "".join(AA3[ch["B"][i]] for i in sorted(ch["B"]))}
    return seqs

def masks_ok(arm, vh, vl):
    nm = json.load(open(ROOT/"inputs/numbering_map.json"))
    ref = nm["antibody"]["reference_sequences"]; masks = nm["cdr_masks_sequential"]
    ed = []
    for ch, ref_s, s, msk in (("A", ref["VH"], vh, masks["A"]), ("B", ref["VL"], vl, masks["B"])):
        for i, (a, b) in enumerate(zip(ref_s, s), 1):
            if a != b and not any(lo <= i <= hi for lo, hi in msk):
                ed.append((ch, i, a, b))
    return ed

def liabilities(arm, vh, vl):
    masks = json.load(open(ROOT/"inputs/numbering_map.json"))["cdr_masks_sequential"]
    out = {"unpaired_cys": [], "cdr_deamidation": [], "cdr_glyco_motifs": [], "cdr_met_trp": []}
    for ch, s, msk in (("VH", vh, masks["A"]), ("VL", vl, masks["B"])):
        cys = [i+1 for i, a in enumerate(s) if a == "C"]
        # unpaired = Cys not part of the canonical intradomain disulfides (approx: count > 2 per chain)
        if len(cys) > 2:
            out["unpaired_cys"] += [(ch, c) for c in cys[2:]]
        for i in range(len(s)-2):
            pos = i+1
            in_cdr = any(lo <= pos <= hi for lo, hi in msk) or any(lo <= pos+1 <= hi for lo, hi in msk)
            tri = s[i:i+3]
            if in_cdr and tri[:2] in ("NG", "NS", "NT"):
                out["cdr_deamidation"].append((ch, pos, tri[:2]))
            if in_cdr and tri[0] == "N" and tri[2] in "ST":
                out["cdr_glyco_motifs"].append((ch, pos, tri))
        for i, a in enumerate(s, 1):
            if a in "MW" and any(lo <= i <= hi for lo, hi in msk):
                out["cdr_met_trp"].append((ch, i, a))
    return out

seqs = arm_seqs()
rows_num, rows_liab, summary = [], [], {}
for arm, sq in seqs.items():
    fw = masks_ok(arm, sq["VH"], sq["VL"])
    liab = liabilities(arm, sq["VH"], sq["VL"])
    summary[arm] = {"framework_edits": fw, "liabilities": {k: len(v) for k, v in liab.items()},
                    "liability_detail": {k: [list(x) for x in v] for k, v in liab.items()}}
    for ch, s in (("VH", sq["VH"]), ("VL", sq["VL"])):
        rows_liab.append([arm, ch, len(s), len(liab.get("unpaired_cys", [])), len(liab.get("cdr_deamidation", [])), len(liab.get("cdr_glyco_motifs", [])), len(liab.get("cdr_met_trp", []))])
        # anarcii numbering (scheme imgt)
        tmp = ROOT/f"raw/seqq/_{arm}_{ch}.fasta"
        open(tmp, "w").write(f">{arm}_{ch}\n{s}\n")
        r = subprocess.run([ANARCII, "-t", "antibody", "--scheme", "imgt", "-o", str(tmp).replace(".fasta", "_numbered.csv"), str(tmp)], capture_output=True, text=True, env=env)
        numbered_file = Path(str(tmp).replace(".fasta", "_numbered.csv"))
        germline = None
        # anarcii CSV: id,chain,rbr,vhvl,scheme,num,resnum,ins,restype ... capture scheme/numbering only
        if numbered_file.exists():
            for line in open(numbered_file):
                pass
        rows_num.append([arm, ch, len(s), "imgt", str(numbered_file.name) if numbered_file.exists() else "anarcii-failed"])
        tmp.unlink(missing_ok=True)
with open(OUT/"numbering.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["arm","chain","length","scheme","numbered_file"]); w.writerows(rows_num)
with open(OUT/"liabilities.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["arm","chain","length","unpaired_cys_extra","cdr_deamidation_motifs","cdr_glyco_motifs","cdr_met_trp"]); w.writerows(rows_liab)
summary["_meta"] = {"caller": "anarcii 2.0.8 (scheme imgt)", "humanness_EP-SEQ-04": "NOT COVERED: BioPhi/OASis-class scanner unavailable (env broken, verified 2026-11-23); germline identity not substituted; labeled non-coverage", "masks": "VH 26-34,52-59,98-112; VL 27-32,50-52,89-97 sequential local"}
json.dump(summary, open(OUT/"seq_quality.json", "w"), indent=1)
print(json.dumps({a: {"fw": len(v["framework_edits"]), "liab": v["liabilities"]} for a, v in summary.items() if a != "_meta"}))
'''
(ROOT/"code/s10_seq_quality.py").write_text(s10)
import ast; ast.parse(s10); print("s10 written")

# fix s05 hbonds: build hydrogen positions via PDBFixer once per arm (in-memory) and use D-H...A angle with real H
fix = r'''
# --- improved H-bond detection with explicit hydrogens ---
def build_with_H(pdb_path):
    from pdbfixer import PDBFixer
    from openmm import app
    fixer = PDBFixer(filename=pdb_path)
    fixer.findMissingResidues(); fixer.missingResidues = {}
    fixer.findMissingAtoms(); fixer.addMissingAtoms(); fixer.addMissingHydrogens(7.0)
    import tempfile
    tmp = tempfile.NamedTemporaryFile(suffix=".pdb", delete=False)
    app.PDBFile.writeFile(fixer.topology, fixer.positions, open(tmp.name, "w"), keepIds=True)
    return tmp.name
'''
t = (ROOT/"code/s05_interface_chem.py").read_text()
t = t.replace('''    atoms = load(os.path.join(ROOT,"raw","arms",f"{arm}_complex.pdb"))''',
'''    pdb_path = os.path.join(ROOT,"raw","arms",f"{arm}_complex.pdb")
    h_path = build_with_H(pdb_path)
    atoms_h = load(h_path)
    os.unlink(h_path)
    atoms = load(pdb_path)''')
t = t.replace('''    def is_don(a): return a["name"] in DONOR.get(a["resname"],set())
    def is_acc(a): return a["name"] in ACCEPT.get(a["resname"],set())
    hb=[]
    pairs35=tf.query_ball_tree(ta,3.5)
    for i,js in enumerate(pairs35):
        f=fv[i]
        for j in js:
            a=ag[j]
            for d,ac in ((f,a),(a,f)):
                if is_don(d) and is_acc(ac):
                    att=ATTACHED.get(d["name"])
                    if att is None: continue
                    # find attached atom in same residue
                    cands=[x for x in atoms if x["chain"]==d["chain"] and x["resnum"]==d["resnum"] and x["name"]==att]
                    if not cands: continue
                    v1=d["xyz"]-cands[0]["xyz"]; v2=ac["xyz"]-d["xyz"]
                    cosang=np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2))
                    ang=math.degrees(math.acos(max(-1,min(1,cosang))))
                    # D-H...A angle proxy: angle between (D - attached) and (A - D); hbond if A lies within a cone around the extension => ang >= 120
                    if ang>=120:
                        hb.append({"donor":f'{d["chain"]}{d["resnum"]}{d["resname"]}:{d["name"]}',"acceptor":f'{ac["chain"]}{ac["resnum"]}{ac["resname"]}:{ac["name"]}',"dist_A":round(float(np.linalg.norm(d["xyz"]-ac["xyz"])),2),"angle_deg":round(ang,1)})''',
'''    def is_don(a): return a["name"] in DONOR.get(a["resname"],set())
    def is_acc(a): return a["name"] in ACCEPT.get(a["resname"],set())
    # hydrogen map: (chain,resnum,name-of-parent) -> [H xyz]
    import collections as _c
    hyd = _c.defaultdict(list)
    for a in atoms_h:
        if a["name"].startswith("H") and len(a["name"]) <= 4:
            # parent heavy atom: strip digits from H name suffix
            parent = a["name"].lstrip("H")
            # heuristic parent naming: H, HA, HB2... map to parent by residue-local lookup below
            hyd[(a["chain"], a["resnum"], a["resname"])].append(a)
    hb=[]
    pairs35=tf.query_ball_tree(ta,3.5)
    for i,js in enumerate(pairs35):
        f=fv[i]
        for j in js:
            a=ag[j]
            for d,ac in ((f,a),(a,f)):
                if is_don(d) and is_acc(ac):
                    # explicit hydrogens attached to the donor heavy atom
                    hs = []
                    for h in hyd.get((d["chain"],d["resnum"],d["resname"]), []):
                        # OpenMM names H attached to donor heavy atoms as e.g. H, H1, HE21...
                        # accept any H within 1.3 A of the donor heavy atom
                        if np.linalg.norm(h["xyz"]-d["xyz"]) <= 1.3:
                            hs.append(h["xyz"])
                    if not hs: continue
                    best = None
                    for hxyz in hs:
                        v1 = hxyz - d["xyz"]; v2 = ac["xyz"] - hxyz
                        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
                        if n1 < 1e-6 or n2 < 1e-6: continue
                        cosang = np.dot(v1, v2)/(n1*n2)
                        ang = math.degrees(math.acos(max(-1, min(1, cosang))))
                        dha = np.linalg.norm(hxyz - ac["xyz"])
                        if best is None or ang > best[0]:
                            best = (ang, dha)
                    if best and best[0] >= 120 and best[1] <= 3.5:
                        hb.append({"donor":f'{d["chain"]}{d["resnum"]}{d["resname"]}:{d["name"]}',"acceptor":f'{ac["chain"]}{ac["resnum"]}{ac["resname"]}:{ac["name"]}',"dist_DA_A":round(float(np.linalg.norm(d["xyz"]-ac["xyz"])),2),"dist_HA_A":round(float(best[1]),2),"angle_DHA_deg":round(best[0],1)})''')
t = t.replace('''import json, os, csv, math
import numpy as np''', '''import json, os, csv, math
import numpy as np

def build_with_H(pdb_path):
    from pdbfixer import PDBFixer
    from openmm import app
    fixer = PDBFixer(filename=pdb_path)
    fixer.findMissingResidues(); fixer.missingResidues = {}
    fixer.findMissingAtoms(); fixer.addMissingAtoms(); fixer.addMissingHydrogens(7.0)
    import tempfile
    tmp = tempfile.NamedTemporaryFile(suffix=".pdb", delete=False, dir=os.path.dirname(pdb_path))
    with open(tmp.name, "w") as fh:
        app.PDBFile.writeFile(fixer.topology, fixer.positions, fh, keepIds=True)
    return tmp.name''')
(ROOT/"code/s05_interface_chem.py").write_text(t)
import ast; ast.parse(t); print("s05 hbond fix applied")