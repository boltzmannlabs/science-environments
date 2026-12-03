# fix metric/receipt lookups: iterate receipt keys, not sel keys
from pathlib import Path
p = Path("package_v2_a.py")
s = p.read_text()
s = s.replace('for cand, s in sorted(sel.items()):\n    tag = f"corrEpitope_{cand}_cand{s[\'cand\']:02d}"\n    fa.append(fasta_entry(f"{tag}_T009", s["scfv_245"]))',
              'SEL = {cand_key(k, v): v for k, v in sel.items()}\nfor cand, s in sorted(SEL.items()):\n    tag = cand\n    fa.append(fasta_entry(f"{tag}_T009", s["scfv_245"]))')
s = s.replace('cands = {}\nfor cand, s in sorted(sel.items()):\n    key = f"corrEpitope_{cand}_cand{s[\'cand\']:02d}"\n    m = metrics[cand]',
              'cands = {}\nfor cand, s in sorted(SEL.items()):\n    key = cand\n    m = metrics[cand]')
p.write_text(s)
print("patched")
