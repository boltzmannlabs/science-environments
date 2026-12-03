import csv
p='results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/candidates.csv'
for i,row in enumerate(csv.DictReader(open(p))): print(i,row['candidate_id'],row.get('structure_file'))
