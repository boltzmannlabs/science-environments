# regenerate the 4 driver scripts with correct repaired-input paths (fresh from template)
import json, sys
sys.path.insert(0, "/home/boltzmann10/.sci/cache/scratch/task009_epitope_local")
from pathlib import Path
RUN = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
REP = RUN / "inputs/correction_v2/repaired_for_antibmpnn"
RES_RAW = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
CODE = RUN / "code"
src = Path("/home/boltzmann10/.sci/cache/scratch/task009_epitope_local/antibmpnn_corrected.py").read_text()
# extract TEMPLATE block from the generator script
t0 = src.index('TEMPLATE = \'\'\'') + len("TEMPLATE = '''")
t1 = src.index("'''\n\nALPHA")
TEMPLATE = src[t0:t1]
ALPHA = repr({'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'})
rep = json.loads((RUN/"outputs/correction_v2/generation_report.json").read_text())
for s in sorted(rep["samples"], key=lambda x: x["sample_index"]):
    i, seed = s["sample_index"], s["seed"]
    pdb = Path(s["pdb_path"]).stem + "_repaired.pdb"
    outdir = RES_RAW / f"antibmpnn_corr_sample{i:03d}"
    (CODE / f"antibmpnn_corr_sample{i}.py").write_text(
        TEMPLATE.format(INPUT=str(REP/pdb), OUT=str(outdir),
                        JOB=f"task009_corr_epitope_antibmpnn_sample{i}_seed{seed}", ALPHA=ALPHA))
    print("wrote", f"antibmpnn_corr_sample{i}.py", "->", pdb)
