from pathlib import Path
RUN = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
OUTD = RUN / "outputs/correction_v2"
REP = RUN / "inputs/correction_v2/repaired_for_antibmpnn"
import json
rep = json.loads((OUTD/"generation_report.json").read_text())
for s in rep["samples"]:
    src = Path(s["pdb_path"]); dst = REP / (src.stem + "_repaired.pdb")
    n_res = set()
    with open(src) as f, open(dst, "w") as g:
        for ln in f:
            if ln.startswith("ATOM") and ln[17:20] == "UNK":
                ch, rn = ln[21], int(ln[22:26])
                n_res.add((ch, rn))
                ln = ln[:17] + "GLY" + ln[20:]
            g.write(ln)
    assert len(n_res) == 48, f"expected 48 design residues, got {len(n_res)}"
    print(dst.name, "48 design residues UNK->GLY (sequence-alphabet placeholder; coordinates unchanged)")
