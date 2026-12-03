from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s01_adopt_library.py"
t = p.read_text()
t = t.replace('''def parse_mut(ml):
    return json.loads(ml) if ml and ml not in ("[]", "") else []''',
'''import ast
def parse_mut(ml):
    ml = (ml or "").strip()
    if not ml or ml == "[]":
        return []
    v = ast.literal_eval(ml)
    return [(int(a), str(b), str(c)) for a, b, c in v]''')
# also drop the unused fasta pairing block to avoid confusion
t = t.replace('''# AntiBMPNN FASTA records: each sample has heavy and light chains (cropped to variable domain)
# Order in file alternates; identify by length match to cropped domain (~121 heavy)
heavies, lights = {}, {}
for k, v in recs.items():
    (heavies if len(v) < 107 else lights)[k] = v
# Actually heavy ~121-122 > light ~106: classify by length threshold
heavies, lights = {}, {}
for k, v in recs.items():
    if len(v) >= 115: heavies[k] = v
    else: lights[k] = v
if len(heavies) != 40 or len(lights) != 40:
    # fallback: pair by sample index order in file
    order = list(recs)
    heavies = {order[i]: recs[order[i]] for i in range(0, len(order), 2)}
    lights = {order[i]: recs[order[i]] for i in range(1, len(order), 2)}
    print("pairing fallback by file order; heavy lens", {k: len(v) for k, v in list(heavies.items())[:2]}, file=sys.stderr)
''', '''# raw AntiBMPNN FASTA retained for provenance (cropped variable-domain records);
# full-length sequences are rebuilt from the per-position mutation record in candidates_qc.csv.
n_raw_records = len(recs)
raw_lengths = sorted({len(v) for v in recs.values()})
''')
t = t.replace('''# map to raw fasta pairs for provenance (best effort: same length equality check)
fa_pairs = []
hkeys = sorted(heavies, key=lambda k: k); lkeys = sorted(lights, key=lambda k: k)
''', '')
t = t.replace(''' "raw_fasta": str(fa),''', ''' "raw_fasta": str(fa), "raw_fasta_records": n_raw_records, "raw_fasta_record_lengths": raw_lengths,''')
p.write_text(t)
import subprocess
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python", str(p)], capture_output=True, text=True, cwd=str(ROOT))
print("EXIT", r.returncode); print(r.stdout[-600:]); print("STDERR", r.stderr[-400:])