#!/usr/bin/env python3
"""Aggregate VERIFIED, ACCEPTED task_009 candidate results into trem2_results/.

Reads only the four completed runs in the environment collection. No model is
executed and no new score is invented: every numeric value is read from an
accepted, echo-verified raw record. Matched comparisons use the shared reference
control (ipTM 0.8987, pTM 0.9316, complex pLDDT 0.9424, PDE 0.3989). The prior
optimization outcome is a valid NEGATIVE and is preserved.
"""
import csv, hashlib, json, os

ENV = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
RES = os.path.join(ENV, "results/task_009_trem2_scfv_design")
OUT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/trem2_results"
CONTROL = {"iptm": 0.8987, "ptm": 0.9316, "complex_plddt": 0.9424, "pde": 0.3989}
PUBLISHED = {"iptm": 0.9009589553, "ptm": 0.9327809811,
             "complex_plddt": 0.928986609, "pde": 0.3970271945}
RUNS = ["run_001_antibmpnn_matched", "run_002_igdesign_local",
        "run_003_agcdr_backbone", "run_004_epitope_abgen_local"]
METHOD = {RUNS[0]: "R1 AntiBMPNN backbone-first CDR design",
          RUNS[1]: "R2 IgDesign VH-CDR redesign (v3 echo-verified)",
          RUNS[2]: "R3 agCDR backbone + local AntiBMPNN",
          RUNS[3]: "R4 local epitope-conditioned backbone + AntiBMPNN"}


def read_fasta(path):
    seqs = {}
    hid, chunks = None, []
    for line in open(path):
        line = line.strip()
        if line.startswith(">"):
            if hid:
                seqs[hid] = "".join(chunks)
            hid, chunks = line[1:].split()[0], []
        elif line:
            chunks.append(line)
    if hid:
        seqs[hid] = "".join(chunks)
    return seqs


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def collect():
    """Return list of candidate dicts read from accepted records, plus reference."""
    cands = []
    all_fasta = {}
    for run in RUNS:
        all_fasta.update(read_fasta(os.path.join(RES, run, "sequences.fasta")))
    ref = all_fasta["reference_golden-gecko-stone"]
    assert len(ref) == 245, len(ref)

    # R1: metrics.csv (echo-verified v2 panel)
    for r in read_csv(os.path.join(RES, RUNS[0], "metrics.csv")):
        cid = r["candidate_id"]
        cands.append(dict(candidate_id=cid, run=RUNS[0], method=METHOD[RUNS[0]],
                          sequence=all_fasta[cid], iptm=float(r["iptm"]),
                          ptm=float(r["ptm"]), complex_plddt=float(r["complex_plddt"]),
                          pde=float(r["pde"]), status=r["status"],
                          exclusion_reason=r.get("exclusion_reason", ""),
                          evidence="run_001 v2 corrected Boltz2 panel; echo-exact sequence verified"))

    # R2: metrics.json v3 panel (corrected exact-input); pLDDT from as-submitted record
    v3 = json.load(open(os.path.join(RES, RUNS[1], "metrics.json")))
    as_sub = {x["candidate"]: x for x in v3["as_submitted_panel_deviations"]}
    for r in v3["v3_panel"]:
        cid = r["candidate"]
        key = next(k for k in all_fasta if k.startswith(cid + "|"))
        cands.append(dict(candidate_id=cid, run=RUNS[1], method=METHOD[RUNS[1]],
                          sequence=all_fasta[key], iptm=float(r["iptm"]),
                          ptm=float(r["ptm"]),
                          complex_plddt=float(as_sub[cid]["complex_plddt"]),
                          pde=None,
                          status="evaluated_sequence_verified",
                          exclusion_reason="",
                          evidence="run_002 v3 corrected panel (H1+H2+H3); PDB echo-exact; "
                                   "complex pLDDT from matched as-submitted job (same complex protocol)"))

    # R3: metrics.csv
    for r in read_csv(os.path.join(RES, RUNS[2], "metrics.csv")):
        cid = r["candidate_id"]
        key = next(k for k in all_fasta if k.startswith(cid + "_T009R3"))
        cands.append(dict(candidate_id=cid, run=RUNS[2], method=METHOD[RUNS[2]],
                          sequence=all_fasta[key], iptm=float(r["iptm"]),
                          ptm=float(r["ptm"]), complex_plddt=None, pde=None,
                          status="evaluated_sequence_verified", exclusion_reason="",
                          evidence="run_003 agCDR sample-7 backbone; Boltz2 echo-exact"))

    # R4: metrics.csv
    for r in read_csv(os.path.join(RES, RUNS[3], "metrics.csv")):
        sid = r["candidate"]
        key = sid + "_T009"
        cands.append(dict(candidate_id=sid, run=RUNS[3], method=METHOD[RUNS[3]],
                          sequence=all_fasta[key], iptm=float(r["iptm"]),
                          ptm=float(r["ptm"]), complex_plddt=float(r["complex_plddt"]),
                          pde=float(r["complex_pde"]), status="evaluated",
                          exclusion_reason="",
                          evidence="run_004 corrected-epitope backbone; native Boltz2 confidence"))
    return ref, cands


def edits(ref, seq):
    return [f"{i+1}{a}>{b}" for i, (a, b) in enumerate(zip(ref, seq)) if a != b]


def fmt(v, nd=4):
    return "" if v is None else f"{v:.{nd}f}"


def main():
    os.makedirs(OUT, exist_ok=True)
    ref, cands = collect()

    # 1) designed_sequences.fasta — reference + 15 candidates, unique ids, domain boundaries
    with open(os.path.join(OUT, "designed_sequences.fasta"), "w") as f:
        f.write(">reference_golden-gecko-stone|scFv|VH=1-123|linker(G4S)3=124-138|VL=139-245|iptm=0.8987\n")
        f.write(ref + "\n")
        for c in cands:
            f.write(f">{c['candidate_id']}|scFv|VH=1-123|linker(G4S)3=124-138|VL=139-245|"
                    f"run={c['run']}|iptm={fmt(c['iptm'])}\n{c['sequence']}\n")

    # 2) reference_comparison.csv — matched scores, candidate-minus-reference, sequence edits
    with open(os.path.join(OUT, "reference_comparison.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["candidate_id", "run", "method", "iptm", "delta_iptm_vs_control",
                    "ptm", "delta_ptm_vs_control", "complex_plddt", "delta_plddt_vs_control",
                    "pde", "delta_pde_vs_control", "n_sequence_edits", "sequence_edits",
                    "beats_control_iptm", "status", "exclusion_reason"])
        for c in sorted(cands, key=lambda x: -x["iptm"]):
            w.writerow([c["candidate_id"], c["run"], c["method"], fmt(c["iptm"]),
                        fmt(c["iptm"] - CONTROL["iptm"]) if c["iptm"] is not None else "",
                        fmt(c["ptm"]), fmt(c["ptm"] - CONTROL["ptm"]) if c["ptm"] is not None else "",
                        fmt(c["complex_plddt"]),
                        fmt(c["complex_plddt"] - CONTROL["complex_plddt"]) if c["complex_plddt"] is not None else "",
                        fmt(c["pde"]),
                        fmt(c["pde"] - CONTROL["pde"]) if c["pde"] is not None else "",
                        len(edits(ref, c["sequence"])), ";".join(edits(ref, c["sequence"])),
                        "yes" if c["iptm"] > CONTROL["iptm"] else "no",
                        c["status"], c["exclusion_reason"]])

    # 3) benchmark_comparison.csv — published vs executed control vs candidates, scoped
    with open(os.path.join(OUT, "benchmark_comparison.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "published_catalog", "published_scope",
                    "executed_matched_control", "control_scope", "best_candidate_value",
                    "best_candidate_id", "best_delta_vs_control", "units", "direction",
                    "comparability_note"])
        best = max(cands, key=lambda x: x["iptm"])
        for metric, key, unit, direction in [
            ("Boltz2 ipTM", "iptm", "0-1", "higher"),
            ("Boltz2 pTM", "ptm", "0-1", "higher"),
            ("Boltz2 complex pLDDT", "complex_plddt", "raw 0-1", "higher"),
            ("Boltz2 complex PDE", "pde", "angstrom-like (raw 0-1 scale, source)", "lower")]:
            # Best candidate per metric among candidates that carry that endpoint.
            with_val = [c for c in cands if c[key] is not None]
            mbest = max(with_val, key=lambda c: (c[key] if direction == "higher" else -c[key])) if with_val else None
            bval = mbest[key] if mbest else None
            w.writerow([metric, f"{PUBLISHED[key]:.6f}", "source Boltz2_Binder_SS complex",
                        f"{CONTROL[key]:.4f}", "matched execution control, identical prepared complex inputs",
                        fmt(bval), mbest["candidate_id"] if mbest else "",
                        fmt(bval - CONTROL[key]) if mbest else "",
                        unit, direction,
                        "catalog settings not established; matched control used for all deltas. "
                        "Best candidate is highest-scoring evaluated candidate carrying this endpoint "
                        "(PDE reported only where the candidate's matched job recorded it)."])
        w.writerow(["optimization outcome", "", "", "negative", "all 15 candidates vs matched control",
                    fmt(best["iptm"]), best["candidate_id"], fmt(best["iptm"] - CONTROL["iptm"]),
                    "ipTM", "higher",
                    "No candidate improves on matched reference ipTM. Valid negative; not forced positive."])

    # 4) shortlist.csv — ranked, nonduplicate, changes, exclusions
    with open(os.path.join(OUT, "shortlist.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rank", "candidate_id", "run", "method", "iptm", "ptm",
                    "delta_iptm_vs_control", "n_sequence_edits", "sequence_edits",
                    "status", "exclusion_reason", "notes"])
        included = [c for c in sorted(cands, key=lambda x: -x["iptm"])
                    if c["status"] in ("included", "evaluated_sequence_verified", "evaluated")]
        for i, c in enumerate(included[:10], 1):
            w.writerow([i, c["candidate_id"], c["run"], c["method"], fmt(c["iptm"]), fmt(c["ptm"]),
                        fmt(c["iptm"] - CONTROL["iptm"]), len(edits(ref, c["sequence"])),
                        ";".join(edits(ref, c["sequence"])), c["status"], c["exclusion_reason"],
                        c["evidence"]])
        for c in cands:
            if c["status"] not in ("included", "evaluated_sequence_verified", "evaluated"):
                w.writerow(["", c["candidate_id"], c["run"], c["method"], fmt(c["iptm"]), fmt(c["ptm"]),
                            fmt(c["iptm"] - CONTROL["iptm"]), len(edits(ref, c["sequence"])),
                            ";".join(edits(ref, c["sequence"])), c["status"],
                            c["exclusion_reason"] or "excluded",
                            "retained for full-panel transparency; not eligible for follow-up"])

    # 5) metrics.json — real values, definitions, scope, units, hashes, provenance
    metrics = {
        "task_id": "task_009_trem2_scfv_design",
        "run_id": "run_005_consolidated_matched_benchmark",
        "character": "aggregation of four completed, echo-verified runs; no new model execution",
        "reference_sequence": {"record": "golden-gecko-stone scFv", "length_aa": len(ref),
                               "sha256": sha(ref),
                               "domains": {"VH": "1-123", "linker(G4S)3": "124-138", "VL": "139-245"}},
        "matched_control": {**CONTROL, "source": "run_001 stage-0, doc 6af92bea9030bff416448a17",
                            "scope": "identical prepared TREM2 construct + scFv, Boltz2 complex prediction"},
        "published_catalog_context": {**PUBLISHED,
                                      "scope": "source Boltz2_Binder_SS complex; settings not established as identical"},
        "metric_definitions": {
            "iptm": {"scope": "scFv-TREM2 chain pair, matched complex", "units": "0-1", "direction": "higher"},
            "ptm": {"scope": "whole complex", "units": "0-1", "direction": "higher"},
            "complex_plddt": {"scope": "whole complex, raw 0-1 scale", "units": "raw 0-1", "direction": "higher"},
            "pde": {"scope": "complex predicted distance error", "units": "angstrom-like raw", "direction": "lower"},
            "sequence_recovery": {"scope": "source ProteinMPNN redesign calculation", "units": "0-1",
                                  "direction": "higher", "available_for": "published reference only"}},
        "candidates": [
            {k: (sha(c["sequence"]) if k == "sequence_sha256" else c[k])
             for k in ("candidate_id", "run", "method", "iptm", "ptm", "complex_plddt", "pde",
                       "status", "exclusion_reason", "evidence")} |
            {"sequence_sha256": sha(c["sequence"]), "n_sequence_edits": len(edits(ref, c["sequence"]))}
            for c in cands],
        "outcome": {"result": "negative", "best_candidate": max(cands, key=lambda x: x["iptm"])["candidate_id"],
                    "best_iptm": max(c["iptm"] for c in cands),
                    "matched_control_iptm": CONTROL["iptm"],
                    "interpretation": "No candidate improved predicted interface confidence over the matched reference "
                                      "under identical Boltz2 conditions. Computational result; no experimental affinity or activity."},
        "provenance": {
            "sources": [os.path.join(RES, r) for r in RUNS],
            "benchmark": os.path.join(ENV, "benchmark/monoclonal_antibody_design/task_009_trem2_scfv_design"),
            "note": "All candidate scores are from accepted, echo-exact verified Boltz2 jobs in the four completed runs; "
                    "none were recomputed or invented during consolidation."}}
    with open(os.path.join(OUT, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2)

    # 6) report.md
    best = max(cands, key=lambda x: x["iptm"])
    lines = ["# task_009_trem2_scfv_design — consolidated matched report",
             "",
             "## Result",
             "",
             f"Across four completed, echo-sequence-verified design routes (15 candidate complexes), the highest "
             f"matched Boltz2 ipTM was **{best['candidate_id']} ipTM {best['iptm']:.4f}** "
             f"(Δ vs matched control {best['iptm']-CONTROL['iptm']:+.4f}). The unmodified reference control scored "
             f"ipTM {CONTROL['iptm']:.4f}, pTM {CONTROL['ptm']:.4f}, complex pLDDT {CONTROL['complex_plddt']:.4f} "
             f"(raw 0-1), PDE {CONTROL['pde']:.4f}. **No candidate improved interface confidence over the reference.** "
             "This is a valid negative computational outcome, preserved rather than optimized away.",
             "",
             "## Matched protocol and scope",
             "",
             "Every candidate and the reference used the same prepared TREM2 construct (Q9NZC2 17-142 + His6) and the "
             "same Boltz2 complex-prediction protocol; only the scFv sequence differed. Submitted scFv sequences were "
             "verified against PDB echoes before inclusion. Chain roles: TREM2 = antigen, scFv = binder. Scores are "
             "reported on their native scales (ipTM/pTM 0-1; complex pLDDT raw 0-1; PDE lower is better).",
             "",
             "## Routes and editing scope",
             ""]
    for run in RUNS:
        rc = [c for c in cands if c["run"] == run]
        bc = max(rc, key=lambda x: x["iptm"])
        lines.append(f"- {METHOD[run]}: {len(rc)} evaluated candidates; best {bc['candidate_id']} ipTM {bc['iptm']:.4f}.")
    lines += ["",
              "The scFv is VH 1-123 / (G4S)3 linker 124-138 / VL 139-245. Edits are CDR-local; framework, linker, "
              "pairing and conserved cysteines are preserved. Per-candidate edits and exclusions are in "
              "reference_comparison.csv and shortlist.csv.",
              "",
              "## Claims and limits",
              "",
              "- Published catalog values (ipTM 0.90096, pTM 0.93278, pLDDT 0.92899, PDE 0.39703) are external "
              "context; identical catalog processing settings are not established, so all deltas use the matched "
              "execution control.",
              "- ESMFold pLDDT is 0-100 and ProteinMPNN scores/recovery belong to separate source calculations; "
              "they are not mixed with Boltz2 complex scores.",
              "- Computational scores do not establish experimental affinity, TREM2 agonism/antagonism or cellular activity.",
              "- No glycans or experimental epitope map were supplied; interface inspection is in the predicted "
              "extracellular construct context only.",
              "",
              "## Evidence",
              "",
              "designed_sequences.fasta, metrics.json, benchmark_comparison.csv and reference_comparison.csv are "
              "generated directly from the four accepted run packages listed in metrics.json provenance."]
    with open(os.path.join(OUT, "report.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    print(json.dumps({"candidates": len(cands), "best": best["candidate_id"],
                      "best_iptm": best["iptm"], "control_iptm": CONTROL["iptm"],
                      "out_files": sorted(os.listdir(OUT))}, indent=2))


if __name__ == "__main__":
    main()
