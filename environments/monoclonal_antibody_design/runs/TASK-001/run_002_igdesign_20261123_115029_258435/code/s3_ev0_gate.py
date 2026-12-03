"""EV-0 gate computation: parse the local Boltz2 trimer output of the UNMODIFIED reference,
compute recall_A vs the frozen crystal 19-set, and write inputs/ev0_gate_result.json.

Gate (frozen D1/D7): recall_A > 0 required before any candidate is scored.
Also extracts record structure verification (chain count/lengths, confidence artifacts)
and computes metrics B/C/D and clashes for the reference as lane-qualification context.
"""
import json, sys
import numpy as np
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
sys.path.insert(0, str(RUN / "code"))
from boltz_metrics import parse_pdb_atoms, interface_contacts, kabsch_rmsd, clash_count, parse_confidence

OUT = RUN / "raw/ev0_reference_records/boltz_run_attempt3"
res = OUT / "boltz_results_reference_trimer"
pred_dir = res / "predictions"
samples = sorted(pred_dir.glob("*"))
assert samples, "no predictions found"
sample = samples[0]
pdb_path = sample / f"{sample.name}_model_0.pdb"
conf_path = sample / f"confidence_{sample.name}_model_0.json"
assert pdb_path.is_file() and conf_path.is_file(), sorted(x.name for x in sample.iterdir())

manifest = json.load(open(RUN / "inputs/prep_manifest.json"))
crystal_5A = manifest["crystal_epitope_targets"]

# crystal sets from the dossier, expressed in deposited numbering (chain C / antibody chains)
crystal_her2 = set()
for r in crystal_5A["her2_5A_19"]:
    numaa = r.split(":")           # e.g. 'C557:PRO' -> ['C557','PRO']
    crystal_her2.add(int(numaa[0][1:]))
crystal_pairs = set()
analysis_path = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization/dossier/derived/1n8z_analysis.json")
analysis = json.load(open(analysis_path))
for ab, ag, _d in analysis["contacts_5A"]["closest_pairs"]:
    crystal_pairs.add((ab, ag))  # e.g. ('B103', 'C593') deposited numbering

atoms = parse_pdb_atoms(pdb_path)
chains = {}
for c, n, ic, aa, an, *_ in atoms:
    chains.setdefault(c, set()).add((n, aa))
chain_summary = {c: sorted({n for n, _ in s}) for c, s in chains.items()}
lengths = {c: len({n for n, _ in s}) for c, s in chains.items()}
print("predicted chains:", lengths)

# map boltz chain letters: fasta order C=HER2(607), H=VH(120), L=VL(107)
seqs = {}
name = None
for l in open(RUN / "raw/ev0_reference_records/reference_trimer.fasta"):
    if l.startswith(">"):
        name = l[1:]
    elif name:
        seqs.setdefault(name, []).append(l.strip())
fa_lens = {k: len("".join(v)) for k, v in seqs.items()}
print("fasta lens:", fa_lens)

# identify chains by length (607 vs 120 vs 107 are unique)
len_to_chain = {}
for c, n in lengths.items():
    len_to_chain.setdefault(n, []).append(c)
HER2C = len_to_chain[607][0]; VHC = len_to_chain[120][0]; VLC = len_to_chain[107][0]

# Metric A: recall of crystal 19-set in predicted HER2 <5A contact set
_, her2_contacts, _pairs = interface_contacts(atoms, {VHC, VLC}, {HER2C}, 5.0)
pred_her2 = {n for (c, n) in her2_contacts}
recall_A = len(pred_her2 & crystal_her2) / len(crystal_her2)
missing = sorted(crystal_her2 - pred_her2)
recovered = sorted(crystal_her2 & pred_her2)

# Metric C: contact-pair recovery (map deposited->output numbering: both 1..N sequential)
mask = json.load(open(RUN / "inputs/mask_declaration.json"))
mask_vh = [p for a, b in [(26, 33), (51, 58), (97, 109)] for p in range(a, b + 1)]
mask_vl = [p for a, b in [(27, 32), (50, 52), (89, 97)] for p in range(a, b + 1)]
pred_pairs = {(f"{VHC}{n1}", f"{HER2C}{n2}") for ((c1, n1), (c2, n2)) in _pairs}
pred_pairs_m = pred_pairs  # output numbering == deposited for Fv chains and HER2 modelled positions? see note below
pair_hits = 0
for ab, ag in crystal_pairs:
    abn, agn = int(ab[1:]), int(ag[1:])
    ab_out = f"{VHC}{abn}" if ab[0] == "B" else f"{VLC}{abn}"
    ag_out = f"{HER2C}{agn}"
    if (ab_out, ag_out) in pred_pairs:
        pair_hits += 1
metric_C = pair_hits / len(crystal_pairs)

# clashes: antibody-HER2 heavy atoms <2.2A
clashes = clash_count(atoms, {VHC, VLC}, {HER2C}, 2.2)

# confidence
conf = parse_confidence(conf_path)

# Metric D needs crystal coords: HER2 CA superposition
aa3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
xtal_atoms = parse_pdb_atoms(RUN / "inputs/1n8z_bac_complex.pdb")
def ca_map(atoms, chain, resid_to_idx=None):
    out = {}
    for c, n, ic, aa, an, x, y, z in atoms:
        if c == chain and an == "CA":
            out[n] = np.array([x, y, z])
    return out
# Boltz renumbers HER2 1..607? check: modelled residues only (581) renumbered or SEQRES gaps preserved?
her2_pred = ca_map(atoms, HER2C)
her2_xtal = ca_map(xtal_atoms, "C")
common = sorted(set(her2_pred) & set(her2_xtal))
P = np.array([her2_pred[n] for n in common]); Q = np.array([her2_xtal[n] for n in common])
rmsd_her2 = kabsch_rmsd(P, Q)
print(f"HER2 CA common residues: {len(common)}; if == 581 numbering is deposited-aligned")

# antibody RMSD after superposing on HER2 (apply transform to antibody CA)
vh_pred = ca_map(atoms, VHC); vl_pred = ca_map(atoms, VLC)
vh_xtal = ca_map(xtal_atoms, "B"); vl_xtal = ca_map(xtal_atoms, "A")
Pc = P - P.mean(0); Qc = Q - Q.mean(0)
H = Pc.T @ Qc; U, S, Vt = np.linalg.svd(H)
d = np.sign(np.linalg.det(Vt.T @ U.T)); D = np.diag([1, 1, d]); R = Vt.T @ D @ U.T
def xform(A):
    return (A - P.mean(0)) @ R + Q.mean(0)  # rotate about predicted centroid, translate to crystal frame
def rmsd_to_xtal(pred, xtal):
    common = sorted(set(pred) & set(xtal))
    A = np.array([pred[n] for n in common]); B = np.array([xtal[n] for n in common])
    Ar = xform(A)
    return float(np.sqrt(((Ar - B) ** 2).sum(1).mean())), len(common)
rmsd_vh, n_vh = rmsd_to_xtal(vh_pred, vh_xtal)
rmsd_vl, n_vl = rmsd_to_xtal(vl_pred, vl_xtal)

result = {
    "stage": "S3_ev0_reference_lane",
    "attempt": 2,
    "lane": "local boltz2 trimer (primary, frozen D1): platform lane schedules pairs only (AG-008)",
    "input": {"fasta": "raw/ev0_reference_records/reference_trimer.fasta", "sha256": "9434d4c2a57b2e9fea4da84e28b7cddcb81238889a725022ffc935f5a450566e",
              "sequences": "HER2 607 (deposited C SEQRES) + reference VH 120 + reference VL 107; single-sequence, no MSA server; model boltz2_conf; diffusion_samples 1; seed 20261123",
              "attempt_1_failure_preserved": "raw/ev0_reference_records/attempt_1_invalid_fasta/ (input_format_failure, no compute)"},
    "predicted_structure": {"pdb": str(pdb_path.relative_to(RUN)), "chains": lengths, "fasta_lens": fa_lens,
                            "chain_map": {"HER2": HER2C, "VH": VHC, "VL": VLC}},
    "record_verification": {"three_chains_present": len(lengths) == 3, "her2_len_607": lengths.get(HER2C) == 607,
                            "vh_len_120": lengths.get(VHC) == 120, "vl_len_107": lengths.get(VLC) == 107},
    "confidence_reference_trimer": conf,
    "retention_metrics": {
        "recall_A_crystal19": recall_A, "recovered": recovered, "missing_from_prediction": missing,
        "metric_C_contact_pair_recovery_47": metric_C,
        "her2_ca_rmsd_to_xtal_A": rmsd_her2, "her2_common_residues": len(common),
        "vh_ca_rmsd_after_her2_superposition": rmsd_vh, "vl_ca_rmsd_after_her2_superposition": rmsd_vl,
        "n_vh_common": n_vh, "n_vl_common": n_vl,
        "interface_clashes_lt2p2A": clashes,
    },
    "gate": {"rule": "recall_A > 0 required before candidate scoring (frozen D1/D7)", "recall_A": recall_A,
             "passed": recall_A > 0,
             "on_fail": "change lane (platform pair lane for per-interface records), never the threshold"},
}
json.dump(result, open(RUN / "inputs/ev0_gate_result.json", "w"), indent=2)
print(json.dumps({"gate_passed": recall_A > 0, "recall_A": round(recall_A, 3), "metric_C": round(metric_C, 3),
                  "her2_rmsd_A": round(rmsd_her2, 2), "clashes": clashes, "iptm": conf.get("iptm")}))
