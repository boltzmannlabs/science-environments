from pathlib import Path
import shutil, json, hashlib, csv, re
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')

def sha(p):
    h=hashlib.sha256(); h.update(p.read_bytes()); return h.hexdigest()
def move_flat_results(task, run):
    root=base/'results'/task; dest=root/run; dest.mkdir(parents=True, exist_ok=True)
    manifest=[]
    for p in list(root.iterdir()):
        if p.name==run or p.name=='README.md': continue
        target=dest/p.name
        if target.exists():
            # preserve rather than overwrite
            target=dest/'evidence'/'legacy_flat'/p.name
            target.parent.mkdir(parents=True, exist_ok=True)
        if p.is_dir(): shutil.move(str(p), str(target))
        else: shutil.move(str(p), str(target))
    return dest

def ensure_dirs(dest):
    for x in ['structures','evidence/raw','evidence/reference','evidence/mappings']:
        (dest/x).mkdir(parents=True, exist_ok=True)

def copy_if(src,dst):
    Path(dst).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dst)

# Task 002
T='task_002_pdl1_epitope_targeted_scfv_design'; run='20261110_rf_antibody_boltz2'
d=move_flat_results(T,run); ensure_dirs(d)
# relocate src outputs to results raw
src=base/'src'/T/'outputs'; raw=d/'evidence/raw/platform_outputs'; raw.mkdir(parents=True,exist_ok=True)
if src.exists():
    for p in list(src.iterdir()): shutil.move(str(p),str(raw/p.name))
    src.rmdir()
# normalized aliases
copy_if(d/'sequences.fasta',d/'designed_sequences.fasta')
copy_if(d/'candidates.csv',d/'shortlist.csv')
copy_if(d/'evidence/metrics_new.json',d/'metrics.json')
report=d/'report.md'
if not report.exists():
    report.write_text('# Task 002 — PD-L1 Epitope-Targeted scFv Design\n\nSee `evidence/original_summary.md`, `evidence/open_source_validation.md` and `evidence/benchmark_comparison.md`. The RF-Antibody fallback generated 20 records, 10 were locally evaluated, and 5 were shortlisted. The epitope-AbGen branch produced no output.\n\nSource execution record: `../../../src/task_002_pdl1_epitope_targeted_scfv_design/runs/20261110_rf_antibody_boltz2/execution.md`.\n')
# task README
(base/'results'/T/'README.md').write_text(f'# {T}\n\nCanonical run: `{run}/`\n\nThe former flat package was relocated into the canonical run directory. Historical/raw platform outputs are under `{run}/evidence/raw/platform_outputs/`.\n')

# Task 003 historical local results
T='task_003_pd1_framework_guided_cdr_design'; run='20261110_local_proteinmpnn_boltz2'
d=move_flat_results(T,run); ensure_dirs(d)
copy_if(d/'sequences.fasta',d/'designed_sequences.fasta')
copy_if(d/'candidates.csv',d/'shortlist.csv')
copy_if(d/'evidence/metrics.json',d/'metrics.json')
if not (d/'report.md').exists():
    srcsum=d/'evidence/original_summary.md'
    (d/'report.md').write_text('# Task 003 — Historical local CDR-H3-only result\n\n'+(srcsum.read_text() if srcsum.exists() else '')+'\n\nThis is the historical local run. It is separate from the pending platform source run `20261110_pd1_framework_stage0_pending`; no platform candidate metrics are assigned to this result.\n')
# create benchmark CSV from published values and local scope
(d/'benchmark_comparison.csv').write_text('record_type,metric,value,unit_or_scale,scope,status,source_or_evidence\npublished,PD1_vscreen_AUROC,0.76,AUROC,745-antibody panel with 27 positives,not_reproduced,benchmark task file\npublished,PD1_top1pct_enrichment,7.41,enrichment factor,745-antibody panel,not_reproduced,benchmark task file\npublished,PD1_design_AUROC,0.95,AUROC,design-campaign analysis,not_reproduced,benchmark task file\npublished,CDR_H3_AAR,0.317,AAR,SAbDab-22-DesignAb aggregate,not_reproduced,benchmark task file\nlocal,H965_ipTM,0.878,0-1,reference control Boltz2 model 0,available,evidence/reference/task003_h965_pd1_confidence.json\nlocal,cand2_ipTM,0.760,0-1,local candidate model 0,available,evidence/confidence/task003_cand2.json\nlocal,cand9_ipTM,0.671,0-1,local candidate model 0,available,evidence/confidence/task003_cand9.json\nlocal,cand11_ipTM,0.652,0-1,local candidate model 0,available,evidence/confidence/task003_cand11.json\n')
(base/'results'/T/'README.md').write_text(f'# {T}\n\nCanonical historical local run: `{run}/`\n\nPending platform source run: `../../../src/{T}/runs/20261110_pd1_framework_stage0_pending/`; it has no scientific results directory because no platform design job was submitted. The historical local run must not be relabeled as the pending platform run.\n')

# Task 004
T='task_004_lcat_reference_fab_cdrh3_reconstruction'; run='20261111_lcat_cdrh3_multworkflow'
d=move_flat_results(T,run); ensure_dirs(d)
copy_if(d/'sequences.fasta',d/'designed_sequences.fasta')
copy_if(d/'candidates.csv',d/'shortlist.csv')
copy_if(d/'evidence/metrics.json',d/'metrics.json')
if not (d/'report.md').exists():
    old=d/'README.md'
    (d/'report.md').write_text(old.read_text() if old.exists() else '# Task 004 results\n')
# identity note
(d/'evidence/mappings/task004_identity_reconciliation.md').write_text('# Task 004 identity reconciliation\n\nAuthoritative input verification: `reference_5BV7.pdb` header identifies PDB 5BV7 as human lecithin–cholesterol acyltransferase (LCAT, L4F/N5D) in complex with an agonistic Fab; Fab chains are B (light) and C (heavy), antigen chain A. The task definition and PDB agree on LCAT. Any DENV-2 wording in older summaries or inherited descriptions is incompatible with the authoritative PDB header and is retained only as a historical wording issue, not used to relabel the artifact.\n')
# source provenance and execution add reconciliation note without overwriting
p=base/'src'/T/'SOURCES.md'; txt=p.read_text();
if 'identity reconciliation' not in txt:
    txt += '\n## Identity reconciliation\n\nThe authoritative task definition and PDB 5BV7 header identify the target as human LCAT (L4F/N5D). Any DENV-2 wording found in inherited descriptions is a stale identity conflict and is not used for relabeling.\n'
    p.write_text(txt)
(base/'results'/T/'README.md').write_text(f'# {T}\n\nCanonical run: `{run}/`\n\nThe former flat scientific package was relocated into the run directory. Identity reconciliation is recorded in `{run}/evidence/mappings/task004_identity_reconciliation.md`.\n')

# Task 005: move legacy flat files into canonical evidence/raw/legacy_flat, retain canonical run
T='task_005_gal3bp_glycan_aware_interface_refinement'; run='20261110_cdrh3_boltz2_glycan_prodigy'
root=base/'results'/T; d=root/run; ensure_dirs(d)
legacy=root/'evidence'/'legacy_flat'; legacy.mkdir(parents=True,exist_ok=True)
for p in list(root.iterdir()):
    if p.name in {run,'evidence','README.md'}: continue
    shutil.move(str(p),str(legacy/p.name))
# move old flat evidence contents if present into legacy_flat/evidence
flat_ev=root/'evidence'
for p in list(flat_ev.iterdir()):
    if p.name in {'legacy_flat'}: continue
    target=legacy/'evidence'/p.name; target.parent.mkdir(parents=True,exist_ok=True)
    shutil.move(str(p),str(target))
(base/'results'/T/'README.md').write_text(f'# {T}\n\nCanonical run: `{run}/`\n\nThe former flat legacy package was moved to `{run}/evidence/legacy_flat/` and retained for provenance.\n')

print('reorganization complete')