from sci_tools import write_file
script = '''"""Extract BioPhi OASis Overview into a candidate-level CSV."""
import openpyxl, csv, json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL=RUN/"evaluation"; HUM=EVAL/"native"/"humanness"
wb=openpyxl.load_workbook(HUM/"oasis_full.xlsx")
ws=wb["Overview"]
hdr=[c.value for c in ws[1]]
rows=[]
for r in ws.iter_rows(min_row=2,values_only=True):
    d=dict(zip(hdr,r))
    rows.append({
      "candidate_id":d["Antibody"],
      "oasis_identity":d["OASis Identity"],
      "oasis_percentile":d["OASis Percentile"],
      "threshold":d["Threshold"],
      "germline_content":d["Germline Content"],
      "heavy_v_germline":d["Heavy V Germline"],
      "heavy_j_germline":d["Heavy J Germline"],
      "heavy_oasis_identity":d["Heavy OASis Identity"],
      "heavy_nonhuman_peptides":str(d["Heavy Non-human peptides"]),
      "method":"BioPhi 1.0.11 OASis, Kabat numbering, relaxed prevalence >=10% of subjects",
      "db":"OASis_9mers_v1.db (552,687,366 peptide rows; 231 subjects; gzip md5 28fa18135b3ef1710970f72b5953cbc5)",
      "native_report":"evaluation/native/humanness/oasis_full.xlsx",
      "native_report_sha256":hashlib.sha256((HUM/"oasis_full.xlsx").read_bytes()).hexdigest(),
    })
with open(HUM/"humanness_results.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("rows",len(rows))
print("parent",[r for r in rows if r["candidate_id"]=="parent_3eakA"][0]["oasis_identity"])
'''
write_file("/home/boltzmann10/.sci/cache/scratch/extract_hum_t6.py", script)
