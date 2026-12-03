import json, csv, hashlib
sel = json.load(open("results/$T/selected_candidates.json"))
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
# sequences.fasta
with open("$R1/sequences.fasta", "w") as f:
    f.write(">native_reference_VH\n" + REF_VH + "\n>native_reference_VL\n" + REF_VL + "\n")
    for c in sel:
        f.write(f">{c['candidate_id']}_VH pool={c['pool']} aar_sum={c['aar_sum']}\n{c['vh']}\n")
    f.write(">shared_VL_all_candidates_and_reference\n" + REF_VL + "\n")
# metrics_summary.json
aar = json.load(open("results/$T/aar_evaluation.json"))
scr = json.load(open("$R1/raw/scrmsd_analysis.json"))
nvc = json.load(open("$R1/raw/native_vs_crystal.json"))
summary = {
  "metric_definitions": {
    "aar": "per-CDR identical-position fraction vs native CDR; length mismatch = 0",
    "fv_scrmsd": "CA RMSD (A) over VH+VL after Kabsch alignment on framework CA (VH non-CDR + all VL)",
    "hcdr_scrmsd": "CA RMSD (A) on declared CDR positions in the framework-defined frame",
    "mean_plddt": "mean per-residue pLDDT (Boltz2/B-factor column; ESMFold/B-factor column)"
  },
  "structural_scope": "Fv (VH 1-122, VL 1-107); CDRs HCDR1 26-33, HCDR2 51-58, HCDR3 97-111 (1-based VH)",
  "native_control_vs_crystal_5i5k_A": nvc["native_vs_crystal"],
  "released_positive_control_A": nvc["released_reference"],
  "aar_endpoints": {k: v for k, v in aar.items() if k.startswith(("run_001", "run_002"))},
  "candidates": {c["candidate_id"]: {
      "vh_sha256_16": hashlib.sha256(c["vh"].encode()).hexdigest()[:16],
      "pool": c["pool"], "aar_sum": c["aar_sum"],
      "boltz2": scr[f"boltz2:{c['candidate_id']}"],
      "esmfold": scr[f"esmfold:{c['candidate_id']}"]} for c in sel},
  "provenance": {
    "antibmpnn_docs": ["6afb34bb7fc9c7f56da82672 (hcdr3only)", "6afb34cbdc1d60e5b46010d6 (hcdr123)"],
    "boltz2_docs": {n: scr_key for n, scr_key in zip(
        ["native","ab_hcdr123_s065","ab_hcdr3only_s045","ig_hcdr123_s069","ig_hcdr123_s063","ig_hcdr3_s002","ig_hcdr3_s031"],
        ["6afb3c52dc1d60e5b460120e","6afb3c747426d09ad749d3c8","6afb3c9775ff2e0d02e6ec64","6afb3ca5c3dde753301b1a9e","6afb3cb4ef7b50fcff15bec7","6afb3cc27fc9c7f56da828d2","6afb4636c3dde753301b1c12 (corrected; original 6afb3cd1ef7b50fcff15bed4 excluded deviation)"])},
    "esmfold": "local fair-esm 2.0.1 esmfold_3B_v0, fp32, 4 recycles, (G4S)3 linker"}
}
json.dump(summary, open("$R1/metrics_summary.json", "w"), indent=1)
print("sequences.fasta + metrics_summary.json written")
