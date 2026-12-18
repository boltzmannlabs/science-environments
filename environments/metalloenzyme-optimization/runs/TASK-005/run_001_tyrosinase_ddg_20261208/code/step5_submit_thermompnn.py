# Step 5: Boltzmann platform submission (one job, no duplicates):
#   boltzmann_upload(zip_path=thermompnn_parent_replicates.zip, job_name=Thermal_MPNN)
#     -> receipt 45e1eb5f20634d119f5565542c2bb214 (validation: checked, no warnings)
#   boltzmann_submit(job_name=Thermal_MPNN, experiment_data={zip_path: <s3 path>})
#     -> doc_id 6b180767bb060b9fb9af5e8f, accepted 2026-12-08T13:34:29Z
#   boltzmann_status(doc_id, job_name) polled in foreground -> Success after 45 s
#   boltzmann_download -> results/TASK-005/run_001_tyrosinase_ddg_20261208/raw/output.zip (3 CSVs)
