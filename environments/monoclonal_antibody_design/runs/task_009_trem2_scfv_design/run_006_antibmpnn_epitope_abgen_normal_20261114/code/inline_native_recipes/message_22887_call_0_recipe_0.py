import csv
rows = list(csv.DictReader(open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_agcdr_backbone/raw/antibmpnn_local_run5/antibmpnn_results.csv")))
h0 = rows[0]["heavy_chain"]
print("H len:", len(h0))
print("first 8:", h0[:8])
print("starts with SM?", h0.startswith("SM"))
REF_VH121 = "EVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
print("H[2:] == REF_VH121?", h0[2:] == REF_VH121 if h0.startswith("SM") else "n/a")
