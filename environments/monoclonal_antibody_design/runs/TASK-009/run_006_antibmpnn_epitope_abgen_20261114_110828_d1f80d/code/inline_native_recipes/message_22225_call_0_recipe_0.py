import json, csv, os
BASE = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_002_igdesign_local"
os.makedirs(BASE, exist_ok=True)
g = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_igdesign_local/outputs/gate_report.json"))
ev = json.load(open(BASE + "/raw/evaluation_summary.json"))
REF_SCfv = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSSGGGGSGGGGSGGGGSDIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"
rows = {r["candidate"]: r for r in ev["as_submitted_panel"]}
rows = dict(sorted(rows.items(), key=lambda kv: -kv[1]["iptm"]))
# fasta: reference + as-submitted top candidates (with the erratum noted)
with open(BASE + "/designed_sequences.fasta", "w") as f:
    f.write(">reference_scFv_TREM2|source=golden-gecko-stone|iptm_ref=0.8987\n" + REF_SCfv + "\n")
    for cand, r in rows.items():
        t = [x for x in g["top4"] if f"cand{x['idx']:03d}" == cand][0]
        f.write(f">{cand}|doc={r['doc_id']}|as_submitted=designed-H1-H3+ref-H2(S54G-revert)|iptm={r['iptm']}\n{t['scfv_full']}\n")
# shortlist
with open(BASE + "/shortlist.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "candidate_id", "doc_id", "iptm", "ptm", "complex_plddt", "cdr_plddt", "atom_contacts_5A", "status", "notes"])
    for rank, (cand, r) in enumerate(rows.items(), 1):
        w.writerow([rank, cand, r["doc_id"], r["iptm"], r["ptm"], r["complex_plddt"], r["cdr_plddt"], r["atom_contacts_5A"],
                    "evaluated_as_submitted", "designed H1/H3 applied; H2 reverted to reference (erratum)"])
json.dump(ev, open(BASE + "/metrics.json", "w"), indent=1)
print("bundle core files written:", sorted(os.listdir(BASE)))
