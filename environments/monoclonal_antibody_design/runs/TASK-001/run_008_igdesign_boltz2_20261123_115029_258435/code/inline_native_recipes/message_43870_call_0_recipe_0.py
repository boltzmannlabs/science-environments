from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s6_s7_metrics.py")
t = p.read_text()

# Fix 1: numeric pair_chains_iptm indices by chain order (C=0, H=1, L=2)
t = t.replace('''    pci = conf.get("pair_chains_iptm") or {}
    iptm_vh_her2 = (pci.get("H") or {}).get("C")
    iptm_vl_her2 = (pci.get("L") or {}).get("C")''',
'''    pci = conf.get("pair_chains_iptm") or {}   # numeric chain-order keys: 0=C(HER2), 1=H(VH), 2=L(VL)
    iptm_vh_her2 = (pci.get("1") or {}).get("0")
    iptm_vl_her2 = (pci.get("2") or {}).get("0")
    iptm_vh_vl = (pci.get("1") or {}).get("2")''')
t = t.replace('"pair_iptm_VH_HER2": iptm_vh_her2, "pair_iptm_VL_HER2": iptm_vl_her2}',
              '"pair_iptm_VH_HER2": iptm_vh_her2, "pair_iptm_VL_HER2": iptm_vl_her2, "pair_iptm_VH_VL": iptm_vh_vl}')

# Fix 2: loop->CDR correspondence derived from crystal contacts restricted to mask positions
t = t.replace('''LOOPS = {  # AG-009 loop->CDR correspondence (deposited numbering, HER2 loops)
    "loop1_C557-561": {"her2": range(557, 562), "ab": {"L": [27, 32], "H": []}},
    "loop2_C570-573": {"her2": range(570, 574), "ab": {"L": [50, 52], "H": []}},
    "loop3_C593-605": {"her2": range(593, 606), "ab": {"H": [97, 109], "L": [89, 97]}},
}''',
'''LOOPS = {  # HER2 epitope loops (deposited C numbering)
    "loop1_C557-561": {"her2": range(557, 562)},
    "loop2_C570-573": {"her2": range(570, 574)},
    "loop3_C593-605": {"her2": range(593, 606)},
}
def _loop_cdr_map():
    """Derive each loop's corresponding CDR positions from the CRYSTAL <5A contacts,
    keeping only antibody positions inside mask (a). A loop is retained by a construct
    when >=1 of its crystal-derived CDR positions still contacts that loop."""
    _, _, xtal_pairs = interface_contacts(parse_pdb_atoms(RUN / "inputs/1n8z_bac_complex.pdb"), {"B", "A"}, {"C"}, 5.0)
    m = {}
    for lname, spec in LOOPS.items():
        pos = set()
        for (c1, n1), (c2, n2) in xtal_pairs:
            if c2 != "C" or n2 not in spec["her2"]:
                continue
            ch = "VH" if c1 == "B" else "VL"
            windows = MASK_VH if ch == "VH" else MASK_VL
            if any(a <= n1 <= b for a, b in windows):
                pos.add((ch, n1))
        m[lname] = pos
    return m
LOOP_CDR = _loop_cdr_map()''')

# Replace the buggy loop-evaluation block with the crystal-derived check
old_block = '''    loops_kept = 0
    loop_detail = {}
    for lname, spec in LOOPS.items():
        her2_res = set(spec["her2"])
        ok = False
        for (c1, n1), (c2, n2) in pairs:
            if c2 == HC and n1 in her2_res:
                pass
        # loop contact from antibody side windows
        for (c1, n1), (c2, n2) in pairs:
            if c2 == HC and n2 in her2_res:
                win = spec["ab"].get("H" if c1 == "H" else "L")
                if win and win[0] <= n1 <= win[1]:
                    ok = True
                # VH CDR3 also contacts loop3 via L per AG-009 note; conservative: any Fv CDR
        # stricter: require contact from the designated CDRs (loop1/2 from VL CDR1/CDR2; loop3 from VH CDR3 or VL CDR3)
        for (c1, n1), (c2, n2) in pairs:
            if c2 == HC and n2 in her2_res:
                if c1 == "L" and lname.startswith("loop1") and 27 <= n1 <= 32: ok = True
                if c1 == "L" and lname.startswith("loop2") and 50 <= n1 <= 52: ok = True
                if lname.startswith("loop3") and ((c1 == "H" and 97 <= n1 <= 109) or (c1 == "L" and 89 <= n1 <= 97)): ok = True
        loop_detail[lname] = ok
        loops_kept += ok
    metric_B = loops_kept / 3.0'''
new_block = '''    loops_kept = 0
    loop_detail = {}
    pred_pairs_mapped = {((("VH" if c1 == "H" else "VL"), n1), n2) for ((c1, n1), (c2, n2)) in pairs if c2 == HC}
    for lname, spec in LOOPS.items():
        ok = False
        for ((ch, n1), n2) in pred_pairs_mapped:
            if n2 in spec["her2"] and (ch, n1) in LOOP_CDR[lname]:
                ok = True
                break
        loop_detail[lname] = ok
        loops_kept += ok
    metric_B = loops_kept / 3.0'''
assert old_block in t
t = t.replace(old_block, new_block)
p.write_text(t)
print("driver fixed (numeric pair iptm + crystal-derived loop map)")
