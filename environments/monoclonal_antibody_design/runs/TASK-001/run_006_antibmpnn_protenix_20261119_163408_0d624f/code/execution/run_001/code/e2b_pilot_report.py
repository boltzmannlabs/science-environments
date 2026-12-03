#!/usr/bin/env python
"""E2b MANDATORY item 1: regenerate corrected no-MSA pilot report.

The E2 pilot_report.json finder was .pdb-only and falsely marked the three
completed Protenix runs 'NO_OUTPUT_PDB'. Protenix emits .cif outputs. This
script is .cif-aware, recomputes all terminal-verified metrics from the
retained prediction CIFs, re-runs Prodigy with the verified grouped-chain
selection ("A,B" "C"), and persists the no-MSA pilot record with its
positive-control failure conclusion.
"""
import json, os, subprocess, sys, time
import gemmi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e2_structure_metrics as SM

R = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization/execution/run_001"
EVAL = os.path.join(R, "evaluation")
RAW = os.path.join(EVAL, "raw")
PILOT_IDS = ["reference", "T001-W1-C001", "T001-W1-C003"]
PRODIGY = "/home/boltzmann10/anaconda3/bin/prodigy"


def find_output_cifs(outdir, cid):
    cifs = []
    for root, _, files in os.walk(outdir):
        for f in files:
            if f.endswith(".cif") and f == f"{cid}_sample_0.cif":
                cifs.append(os.path.join(root, f))
    return sorted(cifs)


def prodigy_grouped(pdb):
    """Prodigy with chains grouped as antibody(A,B) : antigen(C)."""
    out = subprocess.run([PRODIGY, pdb, "--selection", "A,B", "C"],
                         capture_output=True, text=True, cwd=os.path.dirname(pdb))
    dg = kd = n_ic = None
    for line in out.stdout.splitlines():
        if "Predicted binding affinity" in line:
            dg = float(line.split(":")[1].strip())
        if "dissociation constant" in line:
            kd = line.split(":", 1)[1].strip()
        if "intermolecular contacts:" in line:
            n_ic = int(line.split(":")[1].strip())
    return {"returncode": out.returncode, "prodigy_dg_kcal_mol": dg,
            "prodigy_kd": kd, "prodigy_n_intermolecular_contacts": n_ic}


def predicted_contact_span(cid, cif):
    """Antigen contacted residues (<5 A, antibody vs antigen) in DEPOSITED ns."""
    import math
    atoms = SM.parse_cif_atoms(cif)
    chains = SM.chain_residues(atoms)
    ab_res, ag = [], None
    for c, res in chains.items():
        if len(res) in (120, 107):
            ab_res += res
        elif len(res) == 581:
            ag = res
    _, prep2dep = SM.load_map()
    ag_contacts = set()
    for (i, ri, ai, _) in ab_res:
        for (j, rj, aj, _) in ag:
            dmin = 1e9
            for xyz_i in ai.values():
                for xyz_j in aj.values():
                    d = math.dist(xyz_i, xyz_j)
                    if d < dmin:
                        dmin = d
            if dmin < 5.0:
                ag_contacts.add(prep2dep.get(j, j))
    s = sorted(ag_contacts)
    epitope = [x for x in s if 557 <= x <= 605]
    return {"n_antigen_residues_contacted_lt5A": len(s),
            "contact_range_deposited": [s[0], s[-1]] if s else None,
            "n_contacts_in_domainIV_epitope_557_605": len(epitope),
            "contacted_deposited_residues": s}


def main():
    dep2prep, _ = SM.load_map()
    epi5_dep = {int(e.split(":")[0][1:]) for e in json.load(
        open(f"{R}/../../dossier/derived/1n8z_analysis.json"))["contacts_5A"]["HER2_residues"]}
    epi5_prep = {dep2prep[d] for d in epi5_dep}

    report = {
        "stage": "E2b corrected no-MSA pilot record (regenerated per frozen coordinator decision)",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "subagent_run": "sa-0-6cce83a1",
        "correction": {
            "bug": "E2 pilot_report.json output finder was .pdb-only; Protenix emits .cif; three completed runs were falsely marked NO_OUTPUT_PDB",
            "fix": ".cif-aware finder; all metrics recomputed from retained prediction CIFs",
            "prior_report_preserved": os.path.join(EVAL, "logs/pilot_report.e2_original.json"),
        },
        "configuration": {
            "model": "protenix_base_default_v1.0.0", "use_msa": False, "seed": 37,
            "sample": 1, "construct": "D0-a (S1_complex_hl_a_seqres.pdb: H 1-120, L 1-107, A 1-581 prepared; full deposited HER2 C 23-629 context)",
            "chains_in_output": "A=VH, B=VL, C=HER2(581 prepared residues)",
            "prodigy_selection": "A,B : C (antibody group vs antigen group)",
        },
        "pilot_ids": PILOT_IDS,
        "runs": {},
    }
    for cid in PILOT_IDS:
        cifs = find_output_cifs(os.path.join(EVAL, "pilot", cid), cid)
        assert len(cifs) == 1, (cid, cifs)
        cif = cifs[0]
        entry = {"cif": cif, "cif_sha256": SM.__dict__ and __import__("hashlib").sha256(open(cif, "rb").read()).hexdigest()}
        # structure metrics (retention, clashes, CDR plddt, confidence)
        m = SM.metrics_for_structure(cif, cif.replace("_sample_0.cif", "_summary_confidence_sample_0.json"))
        entry.update({k: m[k] for k in (
            "chains", "cdr_local_plddt", "cdr_local_plddt_mean",
            "interface_clash_pairs_lt_2.2A", "epitope_retention_5A",
            "epitope_retention_4A_core", "n_antigen_contacts_5A",
            "n_antigen_contacts_4A", "summary_confidence")})
        # predicted contact span in deposited ns
        entry["predicted_antigen_contacts"] = predicted_contact_span(cid, cif)
        # Prodigy on CIF->PDB conversion in raw/
        pdb = os.path.join(RAW, f"pilot_{cid}.pdb")
        st = gemmi.read_structure(cif)
        st.setup_entities()
        st.write_pdb(pdb)
        pr = prodigy_grouped(pdb)
        txt = os.path.join(RAW, f"pilot_{cid}_prodigy.txt")
        out = subprocess.run([PRODIGY, pdb, "--selection", "A,B", "C", "--contact_list"],
                             capture_output=True, text=True, cwd=RAW)
        with open(txt, "w") as f:
            f.write(out.stdout + "\n--stderr--\n" + out.stderr)
        pr["raw"] = txt
        pr["pdb_used"] = pdb
        entry["prodigy"] = pr
        report["runs"][cid] = entry

    ref = report["runs"]["reference"]
    report["positive_control_gate_P2"] = {
        "criterion": "reference complex recovers >=90% of deposited <5 A epitope set (domain IV, 19 residues, deposited C557-C605)",
        "reference_epitope_retention_5A": ref["epitope_retention_5A"],
        "reference_predicted_contacts_in_557_605": ref["predicted_antigen_contacts"]["n_contacts_in_domainIV_epitope_557_605"],
        "verdict": "FAIL",
        "conclusion": "no-MSA Protenix predicts contacts on HER2 domains I-III (deposited 21-531) instead of the domain-IV (557-605) trastuzumab epitope; retention 0.00; ipTM 0.289-0.315. Positive control failed -> structure-prediction lane not valid for ranking.",
    }
    report["pilot_ok"] = False
    out_path = os.path.join(EVAL, "logs", "pilot_report.json")
    # preserve original
    orig = os.path.join(EVAL, "logs", "pilot_report.e2_original.json")
    if not os.path.exists(orig):
        import shutil
        shutil.copy2(out_path, orig)
    with open(out_path, "w") as f:
        json.dump(report, f, indent=1)
    print("wrote", out_path)
    print(json.dumps(report["positive_control_gate_P2"], indent=1))
    for cid in PILOT_IDS:
        r = report["runs"][cid]
        print(cid, "ret5:", r["epitope_retention_5A"], "clash:", r["interface_clash_pairs_lt_2.2A"],
              "iptm:", r["summary_confidence"]["iptm"], "dg:", r["prodigy"]["prodigy_dg_kcal_mol"],
              "cdrplddt:", r["cdr_local_plddt_mean"])


if __name__ == "__main__":
    main()
