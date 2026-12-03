import csv
RSLT="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
# extend shortlist with supported improvements + unresolved criteria (task requires both columns)
rows=list(csv.reader(open(f"{RSLT}/shortlist.csv")))
print("current header:", rows[0])
new=[["candidate_id","selection_rank","supported_improvements","unresolved_criteria"],
     ["G3BPD-14",1,"iptm 0.68 vs ref 0.32 (2/5 models >=0.5); 0 glycan clashes; germlines retained","pose not reproducible (0/6 pairs persist >=3/5; top2 epitope Jaccard 0.00); Prodigy dG not improved; affinity unmeasured"],
     ["G3BPD-04",2,"iptm 0.66 vs ref 0.32; 0 glycan clashes; germlines retained","pose not reproducible (0/7 pairs persist; top2 Jaccard 0.21 paratope); Prodigy dG not improved; affinity unmeasured"],
     ["G3BPD-17",3,"iptm 0.56 vs ref 0.32; only candidate with salt bridges (2); 0 glycan clashes","pose not reproducible (0/2 pairs persist); Prodigy dG not improved; affinity unmeasured"]]
with open(f"{RSLT}/shortlist.csv","w",newline="") as f:
    csv.writer(f).writerows(new)
print("shortlist.csv rewritten with improvements/unresolved columns")
# verify fasta count
n=sum(1 for l in open(f"{RSLT}/designed_sequences.fasta") if l.startswith(">"))
print("designed_sequences.fasta records:", n)