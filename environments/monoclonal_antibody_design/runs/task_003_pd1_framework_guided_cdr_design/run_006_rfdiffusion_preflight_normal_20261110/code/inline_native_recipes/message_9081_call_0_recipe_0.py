import csv
p='results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/benchmark_comparison.csv'
for i,row in enumerate(csv.reader(open(p))): print(i,len(row),row[:3])
