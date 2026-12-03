#!/usr/bin/env python
"""s05: TC-02 interface chemistry + clash gate on built complexes (frozen definitions).

COUNTING STRING (identical for every arm; written into every output row):
  contacts     = inter-molecular heavy-atom pairs Fv(A,B)-antigen(C) <= 5.0 A
  hbonds       = donor-acceptor heavy-atom pairs <= 3.5 A with explicit-hydrogen D-H...A angle >= 120 deg
                 (hydrogens placed by PDBFixer pH 7.0 in-memory; side-chain AND backbone donors/acceptors; PRO N excluded)
                 - local geometric reimplementation, not PLIP; counting string written into every row
  salt_bridges = charged acid O(-) - base N(+) atom pairs <= 4.0 A; antigen-directed subset reported
  clashes      = severe < 2.0 A; soft 2.0-3.5 A (Fv vs antigen heavy atoms)
  E1 subset    = antigen residues mature 202,209,236,238,239,241,242,246,274-281
Outputs: raw/tc02/<ARM>_chem.json, raw/tc02/summary.csv
"""
import json, os, csv, math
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
    return tmp.name
from scipy.spatial import cKDTree
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "raw", "tc02_v2"); os.makedirs(OUT, exist_ok=True)
E1 = {202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281}
COUNTING = ("contacts: Fv(A,B)-antigen(C) heavy-atom pairs <=5.0 A; hbonds: D-A <=3.5 A, H-A <=3.5 A, D-H-A angle >=120 deg with explicit PDBFixer hydrogens; donors/acceptors include side-chain and backbone amide N / carbonyl O (PRO N excluded); "
            "salt bridges: charged acid-base atom pairs <=4.0 A (antigen-directed subset); clashes severe <2.0 A / soft 2.0-3.5 A; "
            "E1 subset = mature 202,209,236,238,239,241,242,246,274-281")

# donor / acceptor / charged atom chemistry by residue (heavy atoms)
# donors/acceptors: side-chain AND backbone (amide N donor; carbonyl O acceptor) - standard definition;
# PRO N is not a donor (no H). Backbone inclusion is part of the frozen counting string.
_BACKBONE = {"ALA","ARG","ASN","ASP","CYS","GLN","GLU","GLY","HIS","ILE","LEU","LYS","MET","PHE","SER","THR","TRP","TYR","VAL"}
DONOR = {"ARG":{"NE","NH1","NH2"}, "LYS":{"NZ"}, "ASN":{"ND2"}, "GLN":{"NE2"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}}
ACCEPT = {"ASP":{"OD1","OD2"}, "GLU":{"OE1","OE2"}, "ASN":{"OD1"}, "GLN":{"OE1"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}, "MET":{"SD"}}
for _r in _BACKBONE:
    DONOR.setdefault(_r, set()).add("N"); ACCEPT.setdefault(_r, set()).add("O")
ACID = {"ASP":{"OD1","OD2"}, "GLU":{"OE1","OE2"}}
BASE = {"LYS":{"NZ"}, "ARG":{"NE","NH1","NH2"}, "HIS":{"NE1"}}
# heavy atom attached to the donor heavy atom (for angle proxy)
ATTACHED = {"ND2":"CG","NE2":"CD","NZ":"CE","NE":"CD","NH1":"CD","NH2":"CD","ND1":"CG","NE1":"CD2","OG":"CB","OG1":"CB","OH":"CZ"}

def load(p):
    atoms=[]
    for l in open(p):
        if l.startswith("ATOM"):
            atoms.append({"chain":l[21],"resnum":int(l[22:26]),"resname":l[17:20].strip(),"name":l[12:16].strip(),
                          "xyz":np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])})
    return atoms

def analyze(arm):
    pdb_path = os.path.join(ROOT,"raw","arms",f"{arm}_complex.pdb")
    h_path = build_with_H(pdb_path)
    atoms_h = load(h_path)
    os.unlink(h_path)
    atoms = load(pdb_path)
    fv=[a for a in atoms if a["chain"] in "AB"]; ag=[a for a in atoms if a["chain"]=="C"]
    fxyz=np.array([a["xyz"] for a in fv]); axyz=np.array([a["xyz"] for a in ag])
    tf=cKDTree(fxyz); ta=cKDTree(axyz)
    pairs=tf.query_ball_tree(ta,5.0)
    contacts=[]
    for i,js in enumerate(pairs):
        for j in js: contacts.append((fv[i],ag[j]))
    n_contacts=len(contacts)
    # E1-scoped contacts
    e1_contacts=[(f,a) for f,a in contacts if a["resnum"] in E1]
    # residue lists
    fv_res=sorted({(f["chain"],f["resnum"]) for f,a in contacts})
    ag_res=sorted({a["resnum"] for f,a in contacts})
    e1_res_contacted=sorted({a["resnum"] for f,a in e1_contacts})
    # hydrogen bonds
    def is_don(a): return a["name"] in DONOR.get(a["resname"],set())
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
                        # D-H...A angle at the H vertex: vectors H->D and H->A; linear bond ~180 deg
                        v1 = d["xyz"] - hxyz; v2 = ac["xyz"] - hxyz
                        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
                        if n1 < 1e-6 or n2 < 1e-6: continue
                        cosang = np.dot(v1, v2)/(n1*n2)
                        ang = math.degrees(math.acos(max(-1, min(1, cosang))))
                        dha = np.linalg.norm(hxyz - ac["xyz"])
                        if best is None or ang > best[0]:
                            best = (ang, dha)
                    if best and best[0] >= 120 and best[1] <= 3.5:
                        hb.append({"donor":f'{d["chain"]}{d["resnum"]}{d["resname"]}:{d["name"]}',"acceptor":f'{ac["chain"]}{ac["resnum"]}{ac["resname"]}:{ac["name"]}',"dist_DA_A":round(float(np.linalg.norm(d["xyz"]-ac["xyz"])),2),"dist_HA_A":round(float(best[1]),2),"angle_DHA_deg":round(best[0],1)})
    # salt bridges
    sb=[]
    pairs40=tf.query_ball_tree(ta,4.0)
    for i,js in enumerate(pairs40):
        f=fv[i]
        for j in js:
            a=ag[j]
            for acid,base in ((f,a),(a,f)):
                if acid["name"] in ACID.get(acid["resname"],set()) and base["name"] in BASE.get(base["resname"],set()):
                    sb.append({"acid":f'{acid["chain"]}{acid["resnum"]}{acid["resname"]}:{acid["name"]}',"base":f'{base["chain"]}{base["resnum"]}{base["resname"]}:{base["name"]}',"dist_A":round(float(np.linalg.norm(acid["xyz"]-base["xyz"])),2),"antigen_directed":acid["chain"]=="C" or base["chain"]=="C"})
    ag_directed=[s for s in sb if (s["acid"].startswith("C") and s["base"][0] in "AB") or (s["base"].startswith("C") and s["acid"][0] in "AB")]
    # clashes
    pairs2=tf.query_ball_tree(ta,3.5)
    severe=0; soft=0; sev_pairs=[]
    for i,js in enumerate(pairs2):
        for j in js:
            d=np.linalg.norm(fv[i]["xyz"]-ag[j]["xyz"])
            if d<2.0: severe+=1; sev_pairs.append((fv[i]["chain"]+str(fv[i]["resnum"])+fv[i]["name"], "C"+str(ag[j]["resnum"])+ag[j]["name"], round(float(d),2)))
            elif d<3.5: soft+=1
    res={"arm":arm,"counting_string":COUNTING,"n_contacts_le5A":n_contacts,"n_E1_contacts_le5A":len(e1_contacts),
         "fv_interface_residues":[f"{c}{r}" for c,r in fv_res],"antigen_interface_residues":ag_res,"E1_residues_contacted":e1_res_contacted,
         "n_hbonds":len(hb),"hbonds":hb,"hbond_share_of_contacts_pct":round(100*len(hb)/n_contacts,3) if n_contacts else None,
         "n_salt_bridges":len(sb),"salt_bridges":sb,"n_salt_bridges_antigen_directed":len(ag_directed),
         "severe_clashes_lt2A":severe,"severe_clash_pairs":sev_pairs,"soft_clashes_2_3p5A":soft}
    json.dump(res, open(os.path.join(OUT,f"{arm}_chem.json"),"w"), indent=1)
    return res

man=json.load(open(os.path.join(ROOT,"raw","arms","build_manifest_v2.json")))
rows=[]
for arm in man["arms"]:
    r=analyze(arm)
    rows.append([r["arm"],r["n_contacts_le5A"],r["n_E1_contacts_le5A"],len(r["E1_residues_contacted"]),r["n_hbonds"],r["hbond_share_of_contacts_pct"],r["n_salt_bridges"],r["n_salt_bridges_antigen_directed"],r["severe_clashes_lt2A"],r["soft_clashes_2_3p5A"],COUNTING])
with open(os.path.join(OUT,"summary.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["arm","contacts_le5A","E1_contacts_le5A","n_E1_residues_contacted","hbonds","hbond_share_pct_contacts_denominator","salt_bridges","salt_bridges_antigen_directed","severe_clashes_lt2A","soft_clashes_2_3p5A","counting_string"]); w.writerows(rows)
print(json.dumps({r[0]:{"contacts":r[1],"hb":r[4],"sb":r[6],"sev":r[8]} for r in rows}))
