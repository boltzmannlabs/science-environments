import json
from pathlib import Path
# compare input repaired PDB L sequence vs output CSV L for framework regions
p_in = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local/inputs/correction_v2/repaired_for_antibmpnn/trem2_ref_scFv_T009_v2_all_CDR_platform_sample001_seed2027_repaired.pdb")
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open(p_in):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],"").append(AA[ln[17:20].strip()])
print("input L:", seqs["L"])
print("input L len:", len(seqs["L"]))
print("input L 98-107:", seqs["L"][97:107])
print("REF_VL 98-107:", "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTLVTVSS"[97:107])
import csv
rows = list(csv.DictReader(open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample001/antibmpnn_results.csv")))
print("output cand1 L 98-107:", rows[0]["light_chain"][97:107])
print("output cand1 L len:", len(rows[0]["light_chain"]))
