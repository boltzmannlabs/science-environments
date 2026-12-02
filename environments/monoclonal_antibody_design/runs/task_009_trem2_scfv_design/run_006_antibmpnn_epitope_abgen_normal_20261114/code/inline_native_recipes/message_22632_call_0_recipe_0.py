import json, csv, os, subprocess
BASE = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_002_igdesign_local"
v3 = json.load(open(BASE + "/raw/v3_metrics_and_echo.json"))
old = json.load(open(BASE + "/raw/evaluation_summary.json"))
g = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_igdesign_local/outputs/gate_report.json"))

# interface/CDR analysis on v3 structures
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def parse_pdb(path):
    atoms = []
    for ln in open(path):
        if ln.startswith("ATOM"):
            atoms.append((ln[21], int(ln[22:26]), float(ln[30:38]), float(ln[38:46]), float(ln[46:54]), float(ln[60:66]) if ln[60:66].strip() else 0.0))
    return atoms
def contacts(atoms, cutoff=5.0):
    a = [x for x in atoms if x[0]=="A"]; b=[x for x in atoms if x[0]=="B"]
    n=0; pairs=set()
    for x in a:
        for y in b:
            d2=(x[2]-y[2])**2+(x[3]-y[3])**2+(x[4]-y[4])**2
            if d2<cutoff*cutoff: n+=1; pairs.add((x[1],y[1]))
    return n, len(pairs)

rows = []
for cand in sorted(v3, key=lambda c: -(v3[c].get("iptm") or 0)):
    d = v3[cand]
    p = f"{BASE}/structures_v3/{cand}/{cand}_scFv_TREM2_boltz2.pdb"
    atoms = parse_pdb(p)
    n, nr = contacts(atoms)
    bfac = {a[1]: a[5] for a in atoms if a[0]=="B"}
    cdr_res = sorted(set(i+3 for i in list(range(25,33))+list(range(50,58))+list(range(96,110))))
    cdr_plddt = sum(bfac[r] for r in cdr_res if r in bfac)/len([r for r in cdr_res if r in bfac])
    rows.append({"candidate": cand, "doc_id": d["doc_id"], "iptm": round(d["iptm"],4), "ptm": round(d["ptm"],4),
                 "atom_contacts_5A": n, "interface_res_pairs": nr, "cdr_plddt": round(cdr_plddt,2),
                 "echo_exact_match": d["echo_exact_match"],
                 "excluded_as_submitted_doc": {"cand001":"6afb36537fc9c7f56da826c9","cand019":"6afb369d7426d09ad749d1d1","cand067":"6afb36addc1d60e5b460113a","cand016":"6afb36d975ff2e0d02e6eb96"}[cand]})

with open(BASE + "/raw/evaluation_table_v3.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

summary = {
  "panel_of_record": "v3_corrected (designed H1+H2+H3, echo-verified exact)",
  "reference_control": {"iptm": 0.8987, "ptm": 0.9316, "complex_plddt": 0.9424, "doc": "6af92bea9030bff416448a17"},
  "v3_panel": rows,
  "as_submitted_panel_deviations": old["as_submitted_panel"],
  "erratum": old["erratum"],
  "resolution": "4 corrected versioned jobs (docs 6afb3e43/6afb3e4e/6afb3e59/6afb3e64) submitted with programmatic payloads from gate_report after user approval; PDB echo verified exact for all 4; as-submitted jobs retained as excluded deviations.",
}
json.dump(summary, open(BASE + "/metrics.json", "w"), indent=1)

# fasta v2
REF = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSSGGGGSGGGGSGGGGSDIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"
with open(BASE + "/designed_sequences.fasta", "w") as f:
    f.write(">reference_scFv_TREM2|source=golden-gecko-stone|iptm_ref=0.8987\n" + REF + "\n")
    for r in rows:
        t = [x for x in g["top4"] if f"cand{x['idx']:03d}" == r["candidate"]][0]
        f.write(f">{r['candidate']}|doc={r['doc_id']}|v3_corrected_echo_verified|iptm={r['iptm']}\n{t['scfv_full']}\n")

# shortlist v2
with open(BASE + "/shortlist.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank","candidate_id","doc_id","iptm","ptm","cdr_plddt","atom_contacts_5A","status","notes"])
    for rank, r in enumerate(rows, 1):
        note = "excluded deviation doc " + r["excluded_as_submitted_doc"]
        w.writerow([rank, r["candidate"], r["doc_id"], r["iptm"], r["ptm"], r["cdr_plddt"], r["atom_contacts_5A"], "evaluated_v3_corrected", note])

# CHECKSUMS refresh
lines = []
for root, _, files in os.walk(BASE):
    for fn in sorted(files):
        if fn == "CHECKSUMS.sha256": continue
        p = os.path.join(root, fn)
        h = subprocess.run(["sha256sum", p], capture_output=True, text=True).stdout.split()[0]
        lines.append(f"{h}  {os.path.relpath(p, BASE)}")
open(BASE + "/CHECKSUMS.sha256", "w").write("\n".join(sorted(lines)) + "\n")
v = subprocess.run(["sha256sum", "-c", "CHECKSUMS.sha256"], cwd=BASE, capture_output=True, text=True)
print("v3 panel written;", v.stdout.count("OK"), "files checksum-OK")
for r in rows: print(r["candidate"], r["iptm"], r["cdr_plddt"], r["atom_contacts_5A"])
