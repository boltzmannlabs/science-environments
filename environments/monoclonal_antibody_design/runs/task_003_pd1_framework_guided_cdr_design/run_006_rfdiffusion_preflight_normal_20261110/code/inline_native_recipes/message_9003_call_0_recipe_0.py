from pathlib import Path
import shutil,csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
# task2 benchmark CSV from retained metric JSON
p=base/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/benchmark_comparison.csv'
p.write_text('metric,source_value,source_unit,executed_value,executed_unit,scope,comparability,status,source_or_evidence\nGerminal_H5_global_Calpha_RMSD,1.25,angstrom,14.942,angstrom,H5 reference vs published Germinal structure,different_predictor_and_protocol,reported_with_limitation,evidence/metrics.json\nPDL1_epitope_hotspot_engagement,,count,4,5 hotspots,shortlisted recommendations,individual_case_not_paper_aggregate,available,evidence/metrics_new.json\n')
# task4 benchmark copy
src=base/'benchmark/monoclonal_antibody_design/task_004_lcat_reference_fab_cdrh3_reconstruction/benchmark_comparison.csv'
dst=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/benchmark_comparison.csv'
if src.exists(): shutil.copy2(src,dst)
# task5 correct shortlist structure paths to canonical filenames
p=base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/shortlist.csv'
rows=list(csv.DictReader(p.open()))
for r in rows:
    cid=r['candidate_id']; r['structure_file']=f'structures/task005_{cid}_complex.pdb'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print('benchmark and path corrections complete')