import re
for f in ['ref_esmfold.cif','ref_boltz2.cif']:
    print("="*25, f)
    txt = open(f, errors='replace').read()
    # ma_qa_metric block
    m = re.search(r'loop_\n((?:_ma_qa_metric[^\n]*\n)+)(.*?)\n#', txt, re.S)
    if m:
        print(m.group(1))
        body = m.group(2)
        print(body[:800])
    # per-residue QA
    m2 = re.search(r'loop_\n((?:_ma_qa_metric_local[^\n]*\n)+)(.*?)\n#', txt, re.S)
    if m2:
        print("LOCAL cols:", m2.group(1))
        print(m2.group(2)[:300])
