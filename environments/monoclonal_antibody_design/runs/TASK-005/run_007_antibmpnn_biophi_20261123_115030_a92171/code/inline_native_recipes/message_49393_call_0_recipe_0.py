import subprocess, json, csv, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
seqs = json.load(open(ROOT/"raw/seqq_v3/arm_sequences.json"))
outd = ROOT/"raw/seqq_v4"; outd.mkdir(exist_ok=True)
results = {}
for arm, s in seqs.items():
    for ch in ("VH","VL"):
        fa = outd/f"_{arm}_{ch}.fasta"
        fa.write_text(f">{arm}_{ch}\n{s[ch]}\n")
        r = subprocess.run(["/bin/bash","-c",f"cd {outd} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/ANARCI -i {fa.name} -s imgt --restrict {'heavy' if ch=='VH' else 'light'} --csv --assign_germline --use_species human -o {fa.stem}_numbered.csv --outfile_hits {fa.stem}_hits.csv 2>/dev/null"], capture_output=True, text=True, timeout=300)
        hits_f = outd/f"{fa.stem}_hits.csv"
        germ = None
        if hits_f.exists():
            lines = hits_f.read_text().splitlines()
            # ANARCI hits CSV: Id,chain,chain_type,GERMLINE columns... take best (first) hit's germline V gene + identity if present
            hdr = None
            for i, l in enumerate(lines):
                if l.startswith("Id,") or "germline" in l.lower():
                    hdr = l; break
            results[f"{arm}_{ch}"] = {"header": hdr, "first_rows": lines[1:4] if hdr else lines[:4]}
        else:
            results[f"{arm}_{ch}"] = {"error": r.returncode, "stderr": r.stderr[-200:]}
print(json.dumps({k: v for k, v in list(results.items())[:4]}, indent=1)[:2000])