import json, hashlib, shutil, os, csv, datetime
from pathlib import Path
ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
TID = 'task_003_pd1_framework_guided_cdr_design'; RID = 'run_004_diffab_igdesign_comparison'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def cp(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst); return dst
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---------- configs ----------
cfg = {"use_subagent": False, "llm_model": "glm", "llm_version": "5.3",
       "tokens_used": {"input_output": "~1227000", "cache_reads": "~19000000"},
       "time_budget": {"minutes": "~1560"}}
cfgp = ENV/'configs'/TID/f'{RID}.json'
cfgp.write_text(json.dumps(cfg, indent=2)+'\n')

# ---------- src ----------
S = ENV/'src'/TID/RID
(S/'code').mkdir(parents=True, exist_ok=True)
# code: run-specific drivers and evaluation recipes
for rel in ['runs/d1_run.sh','runs/d2_run.sh','runs/c1_run.sh','runs/e1_run.sh','runs/e2_run.sh','runs/e3_run.sh','runs/s1_run.sh','runs/e4_run.sh','runs/e5_run.sh','runs/r1_run.sh','runs/e5_supervisor.sh',
            'runs/W2/w2_design_driver_run004.py','runs/W2/w2_collect_run004.py','runs/W3/w3_collect_run004.py',
            'runs/EVAL/ev_prep.py','runs/EVAL/ev_gateseq.py','runs/EVAL/anarci/anarci_calls.py','runs/EVAL/ev_protenix_prep.py','runs/EVAL/ev_iface.py','runs/EVAL/ev_scores.py','runs/EVAL/ev_seqmetrics.py',
            'runs/EVAL/ev_select_run004.py','runs/EVAL/bz_prep.py','runs/EVAL/boltz2/bz_collect.py','runs/EVAL/boltz2/bz_driver_run004.sh' if (ROOT/'runs/EVAL/boltz2/bz_driver_run004.sh').exists() else 'runs/e5_run.sh',
            'runs/EVAL/r1_assemble_run004.py','runs/EVAL/r1_build_outputs.py','runs/EVAL/r1_build_report.py']:
    src = ROOT/rel
    if src.exists(): cp(src, S/'code'/os.path.basename(rel))
# inputs
I = S/'inputs'
for rel, name in [('inputs/stage0_sequences.fasta','stage0_sequences.fasta'), ('inputs/stage0_complex.pdb','stage0_complex.pdb'),
                  ('inputs/input_manifest.json','input_manifest.json'), ('research/sources/derived_sequences_and_analysis.json','derived_sequences_and_analysis.json'),
                  ('runs/W3/inputs/w3_h3l3_codesign.yml','w3_h3l3_codesign.yml'), ('runs/W3/inputs/prep_stage0_complex_chothia.pdb','prep_stage0_complex_chothia.pdb'),
                  ('runs/W2/inputs/w2_region_map_decision.json','w2_region_map_decision.json'), ('runs/W2/inputs/w2_region_map.json','w2_region_map.json'),
                  ('runs/EVAL/ev_manifest.json','ev_manifest.json'), ('runs/EVAL/ev_eval_pool.json','ev_eval_pool.json'), ('runs/EVAL/ev_gateseq.csv','ev_gateseq.csv')]:
    cp(ROOT/rel, I/name)
ER = I/'execution_records'
for rel, name in [('plan_run004_g1.json','full_config.json'), ('runs/recipe_rebase_diffs.json','tool_details.json')]:
    cp(ROOT/rel, ER/name)
# run_files.csv + saved_artifacts.csv + observable_events.jsonl
files = []
for base in [S, ENV/'results'/TID/RID]:
    if base.exists():
        for p in sorted(base.rglob('*')):
            if p.is_file():
                files.append({'path': str(p.relative_to(ENV)), 'bytes': p.stat().st_size, 'sha256': sha(p)})
import csv as _csv
with open(ER/'run_files.csv','w',newline='') as f:
    w = _csv.DictWriter(f, fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(files)
(ER/'observable_events.jsonl').write_text('')
arts = [{'path': str(p.relative_to(ENV)), 'role': 'result', 'bytes': p.stat().st_size, 'sha256': sha(p)}
        for p in sorted((ENV/'results'/TID/RID).rglob('*')) if p.is_file()] if (ENV/'results'/TID/RID).exists() else []
with open(I/'saved_artifacts.csv','w',newline='') as f:
    w = _csv.DictWriter(f, fieldnames=['path','role','bytes','sha256']); w.writeheader(); w.writerows(arts)
print('src skeleton done; files so far:', len(files))
# logs
LG = S/'logs'
LG.mkdir(exist_ok=True)
print('next: logs, workflow.md, run.yaml, then results package')