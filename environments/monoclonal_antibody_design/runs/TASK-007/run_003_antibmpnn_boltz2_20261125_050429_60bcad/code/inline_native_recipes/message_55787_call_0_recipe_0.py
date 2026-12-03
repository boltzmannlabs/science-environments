from sci_tools import terminal, write_file
import csv, json, hashlib
RES="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"

# Build benchmark_comparison.csv: our S3 values vs published Fig2c + prior local table
# Read our S3 parent + shortlist candidate values from property_predictions.csv
preds=list(csv.DictReader(open(f"{RES}/property_predictions.csv")))
s3={r["candidate_id"]:r for r in preds if r["scope_id"]=="S3"}
short=list(csv.DictReader(open(f"{RES}/shortlist.csv")))

rows=[]
def add(source, seq, pd1, pd2, pd3, label):
    rows.append({"source":source,"sequence":seq,"pd1":pd1,"pd2":pd2,"pd3":pd3,"label":label})

# published Fig 2c (different sequences; juxtaposition only)
pub=[("1_top_cluster","ARSKSTYLSRDSSGYDY","-0.4271","+0.3253","+0.9881"),
     ("2","ARSKSTYLSRDSSGYDY","-0.3929","+0.2118","+0.9858")]
# Only row1 sequence is given; rows 2-10 sequences not in reference -> label unknown
add("published_Fig2c_row1","ARSKSTYLSRDSSGYDY","-0.4271","+0.3253","+0.9881","published top cluster; different sequence, juxtaposition only")
# our parent
p=s3["huJ3_parent"]
add("our_parent_S3",p["scope_sequence"],p["pd1"],p["pd2"],p["pd3"],"fresh in-batch parent, S3 94-110")
# our shortlisted candidates (S3 scope where applicable)
for sh in short:
    cid=sh["candidate_id"]
    if cid in s3:
        c=s3[cid]
        add(f"our_{cid}_{sh['graph']}",c["scope_sequence"],c["pd1"],c["pd2"],c["pd3"],
            f"shortlist {sh['graph']}; delta vs our parent ({sh['d_pd1']},{sh['d_pd2']},{sh['d_pd3']})")

with open(f"{RES}/benchmark_comparison.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=["source","sequence","pd1","pd2","pd3","label"])
    w.writeheader(); w.writerows(rows)

# run.json compact scientific configuration
runjson={
 "task_id":"task_007_huj3_gp120_fixed_framework_design",
 "run_id":"run_001_huj3_cdr_fixed_framework_design",
 "workflow_id":"cdr_fixed_framework_three_graph",
 "preparation":{"parent_sha256":"ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797",
   "frozen_model_sha256":"bab44d652eaab7ba4faf1a5b5ec7daef5e324ace065a321e80f89745088063b1",
   "engine":"Boltz-2 2.2.1 de novo monomer, empty MSA, 3 recycle"},
 "stages":[
  {"id":"P0_prepare","tool":"boltz-2","version":"2.2.1","outputs":["01_preparation/frozen_parent_model.pdb","01_preparation/predeclaration.json"]},
  {"id":"G_generate","tool":["AntiBMPNN antibmpnn_020","vanilla ProteinMPNN v_48_020"],"version":"local checkpoints",
   "parameters":{"num_seq_per_target":1000,"batch_size":10,"sampling_temp":0.1,"backbone_noise":0.0,"seed":37},
   "outputs":["02_generation/g1_cdr1_antibmpnn/seqs/","02_generation/g2_cdr3_pmpnn/seqs/","02_generation/g3_cdr3_antibmpnn/seqs/"]},
  {"id":"V_validity","tool":"compute_properties.py","outputs":["03_validity/validity_report.json"]},
  {"id":"E_properties","tool":"peptides","version":"0.5.0","parameters":{"pH":7.4,"pKscale":"Lehninger","termini":"charged"},
   "outputs":["04_properties/property_predictions.csv","04_properties/raw/"]},
  {"id":"S_select","tool":"compute_properties.py","outputs":["shortlist.csv"]},
  {"id":"R_report","tool":"markdown","outputs":["report.md","benchmark_comparison.csv","metrics.json","designed_sequences.fasta"]}],
 "outcome":"three requested descriptor endpoints computed for parent and all unique valid candidates; benchmark values juxtaposed only",
 "artifacts":{"designed_sequences":"designed_sequences.fasta","property_predictions":"property_predictions.csv",
   "metrics":"metrics.json","shortlist":"shortlist.csv","report":"report.md","benchmark_comparison":"benchmark_comparison.csv"}
}
open(f"{RES}/run.json","w").write(json.dumps(runjson,indent=1)+"\n")
print("benchmark rows:",len(rows))
print("files in bundle:",sorted(f.name for f in __import__('pathlib').Path(RES).iterdir()))
