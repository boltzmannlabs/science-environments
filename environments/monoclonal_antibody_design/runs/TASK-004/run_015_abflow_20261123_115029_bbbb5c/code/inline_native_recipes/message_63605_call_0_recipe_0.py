# S5 package: honest recovery report + comparison + review manifest; environment run_008.
import json, hashlib, csv, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
res=json.load(open(R+'/runs/s9_eval/metrics.json'))
os.makedirs(R+'/lcat_results',exist_ok=True)
report=f"""# Task 4 benchmark recovery — run ID benchmark_recovery_4_5_10_11_20261126T050919Z / task4

## Authorization and scope
User-authorized reopening (2026-11-26) of task_004_lcat_reference_fab_cdrh3_reconstruction. Dedicated NEW ledger at `benchmark_recovery_20261126T050919Z/.execution/ledger.sqlite3` (plan sha 75778061...). Prior completed run and its ledger preserved intact; no old result relabeled. epitope_abgen remains user-excluded (6b044b2f failed, 6b053046 accepted/unknown preserved, never resubmitted or polled). Source exposure honest: PDB 5BV7 public; native H3/pose withheld from all generation inputs; prior-chat exposure recorded.

## Issues addressed
- BM04-01 (candidate structures/interface): WF4-A injected each of the 32 FROZEN H3 sequences into its own full-atom bridge complex (adapter verified: 32/32, 0 failures, only H3 residue names changed) and folded all 32 with AbFlow CSP under both shared locks. Geometric identity gate (reviewer rev.tr4.01) found ALL 32 folds physically invalid (7 CA-CA bonds <2.5 A per candidate, min 0.07 A). WF4-B co-design (paratope_centric_design.ckpt fcc614dc, struct_only=False, on the non-native bridge — distinct conditioning from run_001) also failed geometry (one bond 1.47 A, one 35.42 A). **No valid candidate-specific full-atom complex was obtained; EP3a-c/EP4/EP5-allatom/EP6-DockQ/EP7 contacts+clashes remain explicitly UNAVAILABLE, not zero.** This is a genuine capability/input blocker for the original full-atom objective, not a waiver.
- BM04-02 (agcdr gap negative): preserved as historical negative (job 6b056214... gap discarded, no H3). Not retried. Co-design/agcdr-complete-placeholder qualification recorded; agcdr never redesigns H3 (prior unmasked run AAR 1.0 passthrough), so not used as a generation arm.
- BM04-03 (poor reconstruction): preserved; no positivity shopping.
- BM04-04 (single-case vs aggregate): comparison.csv keeps 5BV7 numbers as context bands vs 60-case aggregates; no reproduction claim.

## Executed evidence
S0 intake (4 hashes verified); S1 injection (32 valid inputs); S2 CSP folds (3 min, 32 outputs, negative geometry); S3 identity/distinctness gate (negative, all excluded); WF4-B co-design (negative geometry); S4 endpoints with definitions frozen PRE-outcome (`endpoint_definitions.json`, radius 15 A, DockQ v1 only, clash 2.0 A). Per-candidate sequence endpoints: AAR mean {res['EP1_mean']} max {res['EP1_max']}; CAAR mean {res['EP2_mean']} max {res['EP2_max']} (12 contact positions @6.6 A). 0 identity-to-native candidates. All structural/interface endpoints UNAVAILABLE with explicit geometric-failure reasons.

## Outcome
Sequence-recovery endpoints recovered; full-atom structure/interface criterion NOT satisfied — exact blocker: both qualified H3-bearing generation routes on this case produced collapsed H3 geometry; no physically valid candidate-specific complex exists for DockQ/contacts/all-atom lDDT. The prior shared-fold values (TM 0.109, lDDT-bb 0.667, EP3a 54.4 A) remain historical negative evidence only and are NOT presented as candidate-specific recovery. Fab1 (not 27C3) identity applies; no agonist claim.

## Deliverables
report_recovery.md (this file), benchmark_comparison_recovery.csv, runs/s9_eval/metrics.json + endpoint_definitions.json, runs/s8_fullatom_candidates/ (all negative raw outputs), runs/s10_codesign/ (co-design negative), review_manifest.sha256.
"""
open(R+'/lcat_results/report_recovery.md','w').write(report)
agg=[('AAR',0.4234,0.1334,res['EP1_mean'],'higher'),('CAAR',0.2824,0.2037,res['EP2_mean'],'higher'),
 ('TM-score (candidate-specific)',0.9736,0.0090,'UNAVAILABLE (invalid structures)','higher'),
 ('lDDT-allatom (candidate-specific)',0.8522,0.0216,'UNAVAILABLE (invalid structures)','higher'),
 ('RMSD Table1 (def-ambiguous)',8.25,4.55,'UNAVAILABLE (invalid structures)','lower'),
 ('DockQ v1',0.423,0.161,'UNAVAILABLE (invalid structures; v2 not installed)','higher'),
 ('contacts/clashes','n/a','n/a','UNAVAILABLE (invalid structures)','per 6.6/2.0 A frozen')]
with open(R+'/lcat_results/benchmark_comparison_recovery.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['metric','published_60case_mean','published_SD','this_recovery_5BV7','direction','note'])
    for a in agg: w.writerow(list(a)+['single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate'])
# environment run_008
for run in ('run_008_benchmark_recovery_fullatom','run_009_codesign_recovery'):
    for sub in ('raw','structures'):
        os.makedirs(f'{ENV}/results/task_004_lcat_reference_fab_cdrh3_reconstruction/{run}/{sub}',exist_ok=True)
rd=f'{ENV}/results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_008_benchmark_recovery_fullatom'
for fn in ('report_recovery.md','benchmark_comparison_recovery.csv'):
    open(rd+'/'+fn,'w').write(open(R+'/lcat_results/'+fn).read())
import shutil
shutil.copyfile(R+'/runs/s9_eval/metrics.json',rd+'/metrics.json')
shutil.copyfile(R+'/runs/s9_eval/endpoint_definitions.json',rd+'/raw/endpoint_definitions.json')
shutil.copyfile(R+'/runs/s8_fullatom_candidates/identity_gate.json',rd+'/raw/identity_gate.json')
json.dump({'run_id':'run_008_benchmark_recovery_fullatom','task_id':'task_004_lcat_reference_fab_cdrh3_reconstruction',
 'outcome':'partial — sequence endpoints recovered; full-atom structure/interface endpoints UNAVAILABLE with explicit geometric-failure blocker',
 'evidence_root':R,'ledger_sha':'75778061...'},open(rd+'/run.json','w'),indent=1)
cfg={'use_subagent':True,'specialist_hierarchy':'antibody-specialist-v2 -> coordinator -> workers (research/review); MAIN executed science',
 'llm_model':'hy4-flash-free','llm_version':'opencode-go','tokens_used':{'input_output':'actual usage not metered in this session'},'time_budget':{'minutes':'~60'}}
json.dump(cfg,open(f'{ENV}/configs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_008_benchmark_recovery_fullatom.json','w'),indent=2)
# review manifest (separate file, no self-reference)
entries=[]
for root,_,files in os.walk(R):
    if '/.execution' in root: continue
    for fn in sorted(files):
        p=os.path.join(root,fn)
        rel=os.path.relpath(p,R)
        if rel=='review_manifest.sha256' or '/injected/' in rel and fn.endswith('.pdb'): continue
        entries.append((rel,hashlib.sha256(open(p,'rb').read()).hexdigest()))
with open(R+'/review_manifest.sha256','w') as f:
    for rel,h in sorted(entries): f.write(f'{h}  {rel}\n')
print('packaged; manifest entries:',len(entries))
