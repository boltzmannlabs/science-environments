from pathlib import Path
RUN = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
OUTD = RUN / "outputs/correction_v2"
REP = RUN / "inputs/correction_v2/repaired_for_antibmpnn"
REP.mkdir(exist_ok=True)
Hdes = set(range(28,36))|set(range(53,61))|set(range(99,113)); Ldes = set(range(27,33))|set(range(50,53))|set(range(89,98))
import json
rep = json.loads((OUTD/"generation_report.json").read_text())
for s in rep["samples"]:
    src = Path(s["pdb_path"]); dst = REP / (src.stem + "_repaired.pdb")
    n = 0
    with open(src) as f, open(dst, "w") as g:
        for ln in f:
            if ln.startswith("ATOM") and ln[17:20] == "UNK":
                ch, rn = ln[21], int(ln[22:26])
                assert (ch=="H" and rn in Hdes) or (ch=="L" and rn in Ldes), f"UNK outside contract design set at {ch}{rn}"
                ln = ln[:17] + "GLY" + ln[20:]
                n += 1
            g.write(ln)
    assert n == 48, f"expected 48 UNK->GLY, got {n}"
    print(dst.name, "repaired", n, "design residues (UNK->GLY placeholder for sequence alphabet only; coordinates unchanged)")
