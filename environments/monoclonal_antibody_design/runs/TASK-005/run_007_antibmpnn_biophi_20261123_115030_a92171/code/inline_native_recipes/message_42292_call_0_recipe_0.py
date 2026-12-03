from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")

s05 = r'''#!/usr/bin/env python
"""s05: TC-02 interface chemistry + clash gate on built complexes (frozen definitions).

COUNTING STRING (identical for every arm; written into every output row):
  contacts     = inter-molecular heavy-atom pairs Fv(A,B)-antigen(C) <= 5.0 A
  hbonds       = donor-acceptor heavy-atom pairs <= 3.5 A with D-H...A angle >= 120 deg
                 (hydrogens are not present in built files; donor/acceptor chemistry assigned
                  from residue chemistry; angle test uses the heavy-atom D-A vector against the
                  candidate donor's attached heavy atom as H-position proxy -> strict geometric
                  definition, undercounts vs PLIP-style analysis; labeled as such)
  salt_bridges = charged acid O(-) - base N(+) atom pairs <= 4.0 A; antigen-directed subset reported
  clashes      = severe < 2.0 A; soft 2.0-3.5 A (Fv vs antigen heavy atoms)
  E1 subset    = antigen residues mature 202,209,236,238,239,241,242,246,274-281
Outputs: raw/tc02/<ARM>_chem.json, raw/tc02/summary.csv
"""
import json, os, csv, math
import numpy as np
from scipy.spatial import cKDTree
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "raw", "tc02"); os.makedirs(OUT, exist_ok=True)
E1 = {202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281}
COUNTING = ("contacts: Fv(A,B)-antigen(C) heavy-atom pairs <=5.0 A; hbonds: D-A <=3.5 A with angle >=120 deg (heavy-atom proxy); "
            "salt bridges: charged acid-base atom pairs <=4.0 A (antigen-directed subset); clashes severe <2.0 A / soft 2.0-3.5 A; "
            "E1 subset = mature 202,209,236,238,239,241,242,246,274-281")

# donor / acceptor / charged atom chemistry by residue (heavy atoms)
DONOR = {"ARG":{"NE","NH1","NH2"}, "LYS":{"NZ"}, "ASN":{"ND2"}, "GLN":{"NE2"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}}
ACCEPT = {"ASP":{"OD1","OD2"}, "GLU":{"OE1","OE2"}, "ASN":{"OD1"}, "GLN":{"OE1"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}, "MET":{"SD"}}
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
    atoms = load(os.path.join(ROOT,"raw","arms",f"{arm}_complex.pdb"))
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
                        hb.append({"donor":f'{d["chain"]}{d["resnum"]}{d["resname"]}:{d["name"]}',"acceptor":f'{ac["chain"]}{ac["resnum"]}{ac["resname"]}:{ac["name"]}',"dist_A":round(float(np.linalg.norm(d["xyz"]-ac["xyz"])),2),"angle_deg":round(ang,1)})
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

man=json.load(open(os.path.join(ROOT,"raw","arms","build_manifest.json")))
rows=[]
for arm in man["arms"]:
    r=analyze(arm)
    rows.append([r["arm"],r["n_contacts_le5A"],r["n_E1_contacts_le5A"],len(r["E1_residues_contacted"]),r["n_hbonds"],r["hbond_share_of_contacts_pct"],r["n_salt_bridges"],r["n_salt_bridges_antigen_directed"],r["severe_clashes_lt2A"],r["soft_clashes_2_3p5A"],COUNTING])
with open(os.path.join(OUT,"summary.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["arm","contacts_le5A","E1_contacts_le5A","n_E1_residues_contacted","hbonds","hbond_share_pct_contacts_denominator","salt_bridges","salt_bridges_antigen_directed","severe_clashes_lt2A","soft_clashes_2_3p5A","counting_string"]); w.writerows(rows)
print(json.dumps({r[0]:{"contacts":r[1],"hb":r[4],"sb":r[6],"sev":r[8]} for r in rows}))
'''
(ROOT/"code/s05_interface_chem.py").write_text(s05)

s06 = r'''#!/usr/bin/env python
"""s06: TC-03 SASA + frozen glycan proxy (EP-ACC-01..04) on built complexes.

Convention (frozen in inputs/glycan_convention_v2.json):
  dSASA_E1 = SASA_E1(protein-only) - SASA_E1(protein + glycan conformer)
  freesasa default classifier, probe 1.4 A; E1 = mature 202-281 window (16 residues, chain C)
  site-wise independent conformers (no cross-product); per-conformer rows + per-site mean/sd
  EP-ACC-04: glycan-antibody clash count (severe <2 A; soft 2-3.5 A) under the same proxy
  EP-ACC-05 context: severe Fv-antigen clashes are computed in s05 (tc02) and reported there.
Never compared numerically to the paper's E1 2.9 / global ~1299 A^2.
"""
import json, os, csv, hashlib
import numpy as np
from scipy.spatial import cKDTree
import freesasa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "raw", "tc03"); os.makedirs(OUT, exist_ok=True)
conv = json.load(open(os.path.join(ROOT, "inputs", "glycan_convention_v2.json")))
E1 = conv["e1_residues_mature"]; SITES = conv["sites_mature"]
CONF_DIR = os.path.join(ROOT, "inputs", "glycan_conformers")
COUNT = ("dSASA = SASA_E1(protein-only) - SASA_E1(protein+glycan conformer); freesasa 2.2.1 probe 1.4 A default classifier; "
         "E1 window mature 202-281; site-wise independent Man5GlcNAc2-scale conformers (no cross-product); NOT comparable to paper 2.9/~1299 A^2")

def read_atoms(p):
    return [(l[21], int(l[22:26]), l[17:20].strip(), l[12:16].strip(), np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])) for l in open(p) if l.startswith("ATOM")]

def sasa_residues(pdb_lines_or_path):
    # freesasa per-residue SASA via result.residueAreas
    import tempfile
    path = pdb_lines_or_path if isinstance(pdb_lines_or_path, str) else None
    if path is None:
        raise ValueError
    struct = freesasa.Structure(path)
    res = freesasa.Calc(struct, {"probe-radius": 1.4})
    out = {}
    for chain, residues in res.residueAreas().items():
        for rnum, r in residues.items():
            out[(chain, int(rnum))] = r.total
    return out

def write_subset(lines, path):
    with open(path, "w") as f: f.writelines(lines); f.write("END\n")

man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest.json")))
summary = []
per_arm = {}
for arm in man["arms"]:
    pdb = os.path.join(ROOT, "raw", "arms", f"{arm}_complex.pdb")
    lines = [l for l in open(pdb) if l.startswith("ATOM")]
    # protein-only (whole complex incl. antibody): E1 SASA on chain C in complex context
    tmp = os.path.join(OUT, f"_{arm}_prot.pdb"); write_subset(lines, tmp)
    base = sasa_residues(tmp)
    sasa_e1_prot = sum(base.get(("C", r), 0.0) for r in E1)
    sasa_ag_prot = sum(v for (ch, r), v in base.items() if ch == "C")
    # antigen-only E1 SASA (context endpoint without antibody) for reference
    ag_only = [l for l in lines if l[21] == "C"]
    tmp2 = os.path.join(OUT, f"_{arm}_agonly.pdb"); write_subset(ag_only, tmp2)
    base_ag = sasa_residues(tmp2)
    sasa_e1_ag_only = sum(base_ag.get(("C", r), 0.0) for r in E1)
    sasa_ag_only_total = sum(base_ag.values())
    # glycan conformers: site-wise
    fv_xyz = np.array([a[4] for a in read_atoms(pdb) if a[0] in "AB"])
    tfv = cKDTree(fv_xyz)
    rows = []
    site_dsasa = {s: [] for s in SITES}
    site_dsasa_global = {s: [] for s in SITES}
    severe = 0; soft = 0
    for s in SITES:
        confs = sorted(f for f in os.listdir(CONF_DIR) if f.startswith(f"N{s}_conf") and f.endswith(".pdb"))
        for cf in confs:
            gly = [l for l in open(os.path.join(CONF_DIR, cf)) if l.startswith("ATOM")]
            combined = os.path.join(OUT, f"_{arm}_{cf}")
            write_subset(lines + gly, combined)
            with_g = sasa_residues(combined)
            e1_g = sum(with_g.get(("C", r), 0.0) for r in E1)
            ag_g = sum(v for (ch, r), v in with_g.items() if ch == "C")
            # NOTE: conformer atoms are written with chain id 'C' and residue = site number; freesasa groups them as residues
            # so subtract their own area from the antigen total for the global figure
            gly_area = sum(v for (ch, r), v in with_g.items() if ch == "C" and r == s and (ch, r) not in base)
            d_e1 = sasa_e1_prot - e1_g
            d_glob = (sasa_ag_prot) - (ag_g - gly_area)
            site_dsasa[s].append(d_e1); site_dsasa_global[s].append(d_glob)
            # glycan-antibody clashes
            gxyz = np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in gly])
            d, _ = tfv.query(gxyz)
            severe += int((d < 2.0).sum()); soft += int(((d >= 2.0) & (d < 3.5)).sum())
            rows.append({"site_mature": s, "conformer": cf, "sasa_e1_with_glycan_A2": round(e1_g, 2), "dSASA_E1_A2": round(d_e1, 2), "dSASA_global_antigen_A2": round(d_glob, 2)})
            os.remove(combined)
    os.remove(tmp); os.remove(tmp2)
    per_site = {s: {"n": len(v), "mean": round(float(np.mean(v)), 2) if v else None, "sd": round(float(np.std(v)), 2) if v else None} for s, v in site_dsasa.items()}
    per_site_g = {s: {"n": len(v), "mean": round(float(np.mean(v)), 2) if v else None, "sd": round(float(np.std(v)), 2) if v else None} for s, v in site_dsasa_global.items()}
    rec = {"arm": arm, "convention": COUNT, "sasa_E1_protein_only_in_complex_A2": round(sasa_e1_prot, 2), "sasa_E1_antigen_only_A2": round(sasa_e1_ag_only, 2),
           "sasa_antigen_total_in_complex_A2": round(sasa_ag_prot, 2), "sasa_antigen_total_alone_A2": round(sasa_ag_only_total, 2),
           "antibody_induced_E1_burial_A2": round(sasa_e1_ag_only - sasa_e1_prot, 2),
           "per_conformer_rows": rows, "per_site_dSASA_E1": per_site, "per_site_dSASA_global": per_site_g,
           "mean_dSASA_E1_all_sites_A2": round(float(np.mean([x for v in site_dsasa.values() for x in v])), 3) if any(site_dsasa.values()) else None,
           "sum_site_mean_dSASA_E1_A2": round(sum(x["mean"] for x in per_site.values() if x["mean"] is not None), 3),
           "sum_site_mean_dSASA_global_A2": round(sum(x["mean"] for x in per_site_g.values() if x["mean"] is not None), 3),
           "glycan_antibody_clashes": {"severe_lt2A": severe, "soft_2_3p5A": soft}}
    json.dump(rec, open(os.path.join(OUT, f"{arm}_sasa.json"), "w"), indent=1)
    summary.append([arm, rec["sasa_E1_protein_only_in_complex_A2"], rec["sasa_E1_antigen_only_A2"], rec["antibody_induced_E1_burial_A2"], rec["mean_dSASA_E1_all_sites_A2"], rec["sum_site_mean_dSASA_E1_A2"], rec["sum_site_mean_dSASA_global_A2"], severe, soft, COUNT])
with open(os.path.join(OUT, "summary.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["arm","sasa_E1_protein_only_in_complex_A2","sasa_E1_antigen_only_A2","antibody_induced_E1_burial_A2","mean_dSASA_E1_A2","sum_site_mean_dSASA_E1_A2","sum_site_mean_dSASA_global_A2","glycan_ab_clash_severe","glycan_ab_clash_soft","convention"]); w.writerows(summary)
print(json.dumps({r[0]:{"E1prot":r[1],"E1agOnly":r[2],"dE1":r[4],"dGlob":r[6],"clash":r[7]} for r in summary}))
'''
(ROOT/"code/s06_sasa_glycan.py").write_text(s06)

s07 = r'''#!/usr/bin/env python
"""s07: TC-05 Prodigy predicted binding dG on the identical structure set as TC-02.
Prodigy local CLI (anaconda base), default settings; chains all (Fv A,B + antigen C).
Outputs: raw/tc05/<ARM>_prodigy.txt, raw/tc05/summary.csv (version recorded).
"""
import json, os, csv, subprocess, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "raw", "tc05"); os.makedirs(OUT, exist_ok=True)
PRODIGY = "/home/boltzmann10/anaconda3/bin/prodigy"
env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV")}
man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest.json")))
ver = subprocess.run([PRODIGY, "--version"], capture_output=True, text=True, env=env).stdout.strip() or "unknown"
rows = []
for arm in man["arms"]:
    pdb = os.path.join(ROOT, "raw", "arms", f"{arm}_complex.pdb")
    r = subprocess.run([PRODIGY, pdb], capture_output=True, text=True, env=env)
    txt = r.stdout + ("\n" + r.stderr if r.returncode else "")
    open(os.path.join(OUT, f"{arm}_prodigy.txt"), "w").write(txt)
    dg = re.search(r"ΔG\s*=\s*([-+]?\d+\.?\d*)\s*kcal/mol", txt) or re.search(r"dg\s*=\s*([-+]?\d+\.?\d*)", txt, re.I)
    val = float(dg.group(1)) if dg else None
    rows.append([arm, val, ver, f"raw/tc05/{arm}_prodigy.txt"])
with open(os.path.join(OUT, "summary.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["arm","prodigy_dG_kcal_mol","version","raw"]); w.writerows(rows)
print(json.dumps({r[0]: r[1] for r in rows}))
'''
(ROOT/"code/s07_prodigy.py").write_text(s07)
print("s05/s06/s07 written")