import csv, glob, json
natives = {"H": "$NATIVE_VH"}
files = glob.glob('**/*.csv', recursive=True)
print("csvs:", files)
for f in files:
    rows = list(csv.DictReader(open(f)))
    print(f, len(rows), "rows; cols:", list(rows[0].keys())[:8] if rows else None)
    for i, r in enumerate(rows[:3]):
        for ch, nat in natives.items():
            key = [k for k in r if 'heavy' in k.lower() or k == ch]
            if key:
                seq = r[key[0]]
                if len(seq) == len(nat):
                    diffs = [j for j in range(len(seq)) if seq[j] != nat[j]]
                    print(f"  row{i} {key[0]}: len {len(seq)}, diff positions (0-based in returned seq):", diffs[:40])
                else:
                    print(f"  row{i} {key[0]}: len {len(seq)} vs native {len(nat)}")
