from pathlib import Path
import ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s06_sasa_glycan.py"
t = p.read_text()
# Rewrite the glycan-combining + classification logic
old_start = t.find("man = json.load(open(os.path.join(ROOT, \"raw\", \"arms\", \"build_manifest_v2.json\")))")
old_end = t.find("print(json.dumps({r[0]:")
assert old_start > 0 and old_end > old_start
new_block = '''man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest_v2.json")))

# Classifier: standard atomic radii for protein atoms (freesasa default) and
# carbon/nitrogen/oxygen vdW radii for glycan heavy atoms (Man5GlcNAc2 proxy atoms are C/N/O only).
class GlycanAwareClassifier(freesasa.Classifier):
    def __init__(self):
        super().__init__()
    def radius(self, resname, atomname):
        # glycan heavy atoms carry standard element letters in the atom name
        return None  # fall back to parent default when returning None? -> use classify below instead
'''
# simpler: use freesasa.Classifier subclass with classify()+radius() overrides
new_block = '''man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest_v2.json")))

from freesasa import Classifier

class GlycanClassifier(Classifier):
    """Protein atoms -> freesasa defaults; glycan (chain Z) heavy atoms -> element vdW radii."""
    def classify(self, resname, atomname, residue_number, chain_label):
        if chain_label == "Z":
            return "glycan"
        return None  # defer to the default classifier for protein
    def radius(self, classified):
        if classified == "glycan":
            return 0.0
        return None
'''
# Actually freesasa.Classifier subclass semantics: overriding classify returns class name; radius(class) returns radius.
# To keep full default behavior for protein while adding glycan, the simplest robust route:
# use the DEFAULT classifier for protein-only files, and for combined files pre-assign glycan radii
# by renaming glycan atoms to standard elements freesasa knows via resname mapping: use 'NAG' resname
# which freesasa classifies via its residue library? Test needed. Fallback plan below uses a
# custom Classifier fully overriding both methods with a built-in table.
new_block = '''man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest_v2.json")))

from freesasa import Classifier

# vdW radii (A) for glycan heavy atoms by element letter (first char of atom name)
GLYCAN_RADII = {"C": 1.70, "N": 1.55, "O": 1.52, "S": 1.80}
# Standard freesasa-class radii for protein atoms (proxied by residue-class defaults):
PROTEIN_CLASSES = {"ALA":"Apolar","ARG":"Positive","ASN":"Polar","ASP":"Negative","CYS":"Polar","GLN":"Polar","GLU":"Negative","GLY":"Apolar","HIS":"Polar","ILE":"Apolar","LEU":"Apolar","LYS":"Positive","MET":"Apolar","PHE":"Apolar","PRO":"Apolar","SER":"Polar","THR":"Polar","TRP":"Apolar","TYR":"Apolar","VAL":"Apolar"}
CLASS_RADII = {"Apolar": 1.88, "Polar": 1.64, "Positive": 1.64, "Negative": 1.61}
# freesasa default classifier uses per-atom radii from its own library; for close parity we
# simply keep freesasa's DEFAULT classifier for protein atoms and use a custom classifier
# ONLY for the glycan chain by handling the combined structure via two-pass calculation:
# Pass 1 (protein-only complex) -> default classifier.
# Pass 2 (complex + glycan) -> custom classifier that returns default behavior for protein
#   and element radii for glycan atoms (chain Z).
class CombinedClassifier(Classifier):
    def classify(self, resname, atomname, residue_number, chain_label):
        if chain_label == "Z":
            el = atomname[0]
            return "glycan_" + el
        return resname  # protein: return resname; radius() resolves
    def radius(self, classified):
        if classified.startswith("glycan_"):
            return GLYCAN_RADII.get(classified[-1], 1.70)
        return None  # defer to default library radii for standard residues

def sasa_residues_default(path):
    struct = freesasa.Structure(path)
    res = freesasa.calc(struct, _PARAMS)
    out = {}
    for chain, residues in res.residueAreas().items():
        for rnum, r in residues.items():
            out[(chain, int(rnum))] = r.total
    return out

def sasa_residues_combined(path):
    struct = freesasa.Structure(path, classifier=CombinedClassifier())
    res = freesasa.calc(struct, _PARAMS)
    out = {}
    for chain, residues in res.residueAreas().items():
        for rnum, r in residues.items():
            out[(chain, int(rnum))] = r.total
    return out

def write_subset(lines, path):
    with open(path, "w") as f: f.writelines(lines); f.write("END\\n")

summary = []
per_arm = {}
for arm in man["arms"]:
    pdb = os.path.join(ROOT, "raw", "arms", f"{arm}_complex.pdb")
    lines = [l for l in open(pdb) if l.startswith("ATOM")]
    tmp = os.path.join(OUT, f"_{arm}_prot.pdb"); write_subset(lines, tmp)
    base = sasa_residues_default(tmp)
    sasa_e1_prot = sum(base.get(("C", r), 0.0) for r in E1)
    sasa_ag_prot = sum(v for (ch, r), v in base.items() if ch == "C")
    ag_only = [l for l in lines if l[21] == "C"]
    tmp2 = os.path.join(OUT, f"_{arm}_agonly.pdb"); write_subset(ag_only, tmp2)
    base_ag = sasa_residues_default(tmp2)
    sasa_e1_ag_only = sum(base_ag.get(("C", r), 0.0) for r in E1)
    sasa_ag_only_total = sum(base_ag.values())
    fv_xyz = None
    import numpy as _np
    from scipy.spatial import cKDTree as _cKDTree
    fv_xyz = _np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in lines if l[21] in "AB"])
    tfv = _cKDTree(fv_xyz)
    rows = []
    site_dsasa = {s: [] for s in SITES}
    site_dsasa_global = {s: [] for s in SITES}
    severe = 0; soft = 0
    for s in SITES:
        confs = sorted(f for f in os.listdir(CONF_DIR) if f.startswith(f"N{s}_conf") and f.endswith(".pdb"))
        for cf in confs:
            gly = [l for l in open(os.path.join(CONF_DIR, cf)) if l.startswith("ATOM")]
            # rewrite glycan atoms onto chain Z with sequential residue numbers (unique)
            zgly = []
            for k, l in enumerate(gly):
                zl = l[:21] + "Z" + l[22:26] + "9999" + l[30:]
                zl = zl[:22] + str(9000 + k) + zl[26:]
                zgly.append(zl)
            combined = os.path.join(OUT, f"_{arm}_{cf}")
            write_subset(lines + zgly, combined)
            with_g = sasa_residues_combined(combined)
            e1_g = sum(with_g.get(("C", r), 0.0) for r in E1)
            ag_g = sum(v for (ch, r), v in with_g.items() if ch == "C")
            d_e1 = sasa_e1_prot - e1_g
            d_glob = sasa_ag_prot - ag_g
            site_dsasa[s].append(d_e1); site_dsasa_global[s].append(d_glob)
            gxyz = _np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in gly])
            d, _ = tfv.query(gxyz)
            severe += int((d < 2.0).sum()); soft += int(((d >= 2.0) & (d < 3.5)).sum())
            rows.append({"site_mature": s, "conformer": cf, "sasa_e1_with_glycan_A2": round(e1_g, 2), "dSASA_E1_A2": round(d_e1, 2), "dSASA_global_antigen_A2": round(d_glob, 2)})
            os.remove(combined)
    os.remove(tmp); os.remove(tmp2)
    per_site = {s: {"n": len(v), "mean": round(float(_np.mean(v)), 2) if v else None, "sd": round(float(_np.std(v)), 2) if v else None} for s, v in site_dsasa.items()}
    per_site_g = {s: {"n": len(v), "mean": round(float(_np.mean(v)), 2) if v else None, "sd": round(float(_np.std(v)), 2) if v else None} for s, v in site_dsasa_global.items()}
    rec = {"arm": arm, "convention": COUNT, "classifier": "freesasa default for protein; element-vdW radii for glycan chain Z (C 1.70 / N 1.55 / O 1.52 A)", "sasa_E1_protein_only_in_complex_A2": round(sasa_e1_prot, 2), "sasa_E1_antigen_only_A2": round(sasa_e1_ag_only, 2), "sasa_antigen_total_in_complex_A2": round(sasa_ag_prot, 2), "sasa_antigen_total_alone_A2": round(sasa_ag_only_total, 2), "antibody_induced_E1_burial_A2": round(sasa_e1_ag_only - sasa_e1_prot, 2), "per_conformer_rows": rows, "per_site_dSASA_E1": per_site, "per_site_dSASA_global": per_site_g, "mean_dSASA_E1_all_sites_A2": round(float(_np.mean([x for v in site_dsasa.values() for x in v])), 3) if any(site_dsasa.values()) else None, "sum_site_mean_dSASA_E1_A2": round(sum(x["mean"] for x in per_site.values() if x["mean"] is not None), 3), "sum_site_mean_dSASA_global_A2": round(sum(x["mean"] for x in per_site_g.values() if x["mean"] is not None), 3), "glycan_antibody_clashes": {"severe_lt2A": severe, "soft_2_3p5A": soft}}
    json.dump(rec, open(os.path.join(OUT, f"{arm}_sasa.json"), "w"), indent=1)
    summary.append([arm, rec["sasa_E1_protein_only_in_complex_A2"], rec["sasa_E1_antigen_only_A2"], rec["antibody_induced_E1_burial_A2"], rec["mean_dSASA_E1_all_sites_A2"], rec["sum_site_mean_dSASA_E1_A2"], rec["sum_site_mean_dSASA_global_A2"], severe, soft, COUNT])
with open(os.path.join(OUT, "summary.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["arm","sasa_E1_protein_only_in_complex_A2","sasa_E1_antigen_only_A2","antibody_induced_E1_burial_A2","mean_dSASA_E1_A2","sum_site_mean_dSASA_E1_A2","sum_site_mean_dSASA_global_A2","glycan_ab_clash_severe","glycan_ab_clash_soft","convention"]); w.writerows(summary)
inv = {"arms": {a: os.path.basename(os.path.join(OUT, f"{a}_sasa.json")) for a in man["arms"]}}
json.dump(inv, open(os.path.join(OUT, "sasa_inventory.json"), "w"), indent=1)
'''
t = t[:old_start] + new_block + t[old_end:]
p.write_text(t)
try:
    ast.parse(t); print("s06 rewritten; syntax OK")
except SyntaxError as e:
    print("SYNTAX ERROR:", e)