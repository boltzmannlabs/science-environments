from pathlib import Path
import json
RUN = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
REP = RUN / "inputs/correction_v2/repaired_for_antibmpnn"
Hdes = set(range(28,36))|set(range(53,61))|set(range(99,113)); Ldes = set(range(27,33))|set(range(50,53))|set(range(89,98))
expected = {("H",r) for r in Hdes} | {("L",r) for r in Ldes}
rep = json.loads((RUN/"outputs/correction_v2/generation_report.json").read_text())
for s in rep["samples"]:
    src = Path(s["pdb_path"]); dst = REP / (src.stem + "_repaired.pdb")
    a, b = src.read_text().splitlines(), dst.read_text().splitlines()
    assert len(a) == len(b), "line count differs"
    changed_ids, other_diff = set(), 0
    for la, lb in zip(a, b):
        if la == lb: continue
        # allowed difference: residue name UNK->GLY only; all other chars identical
        if la[17:20] == "UNK" and lb[17:20] == "GLY" and la[:17] == lb[:17] and la[20:] == lb[20:]:
            changed_ids.add((la[21], int(la[22:26])))
        else:
            other_diff += 1
    print(dst.name[:60], "| changed residues:", len(changed_ids), "== design set:", changed_ids == expected,
          "| non-name diffs:", other_diff, "| total lines:", len(a))
