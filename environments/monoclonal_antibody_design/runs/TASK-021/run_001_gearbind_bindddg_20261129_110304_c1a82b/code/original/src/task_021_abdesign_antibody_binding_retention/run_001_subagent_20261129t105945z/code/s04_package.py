#!/usr/bin/env python3
"""Package the canonical antibody_assessment_bundle deliverables."""
import os, csv, json, hashlib, datetime, shutil
ROOT=os.environ.get("TASK_ROOT","/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_004_final_20261129T163000Z")
SRC=os.path.join(ROOT,"src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z")
RES=os.path.join(ROOT,"results/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z")
os.makedirs(RES,exist_ok=True)
for d in ('raw','structures'): os.makedirs(os.path.join(RES,d),exist_ok=True)
frozen=list(csv.DictReader(open(os.path.join(SRC,'inputs/frozen_panel.csv'))))
scores=list(csv.DictReader(open(os.path.join(SRC,'inputs/frozen_scores.csv'))))
top10=list(csv.DictReader(open(os.path.join(SRC,'inputs/frozen_top10.csv'))))
res=json.load(open(os.path.join(SRC,'raw/validation_results.json')))
byid={r['stable_id']:r for r in scores}

# candidates.csv: full inventory with scoring status
with open(os.path.join(RES,'candidates.csv'),'w',newline='') as f:
    cols=['stable_id','parent_pdb','parent','orig_residue','new_residue','mutation_pos_imgt',
          'renumbered_position_1based','heavy_chain','light_chain','preparation','scoring_status','raw_ddg','oriented_score']
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for r in frozen:
        s=byid.get(r['stable_id'],{})
        w.writerow({'stable_id':r['stable_id'],'parent_pdb':r['parent_pdb'],'parent':r['parent'],
          'orig_residue':r['orig_residue'],'new_residue':r['new_residue'],'mutation_pos_imgt':r['mutation_pos_imgt'],
          'renumbered_position_1based':r['renumbered_position_1based'],'heavy_chain':'A','light_chain':'B',
          'preparation':'cleaned_native_reference','scoring_status':s.get('status','failed'),
          'raw_ddg':s.get('raw_ddg',''),'oriented_score':s.get('oriented_score','')})

# shortlist.csv
with open(os.path.join(RES,'shortlist.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['parent_pdb','rank','stable_id','oriented_score','selection_rule']); w.writeheader(); w.writerows(top10)

# sequences.fasta: paired VH:VL per candidate
with open(os.path.join(RES,'sequences.fasta'),'w') as f:
    for r in frozen:
        f.write(f">{r['stable_id']}|{r['parent_pdb']}|VH\n{r['heavy_variable_sequence']}\n")
        f.write(f">{r['stable_id']}|{r['parent_pdb']}|VL\n{r['light_variable_sequence']}\n")

# benchmark_comparison.csv: source-reported context vs newly calculated, separated
bcols=['record_scope','method','metric','value','ci95_low','ci95_high','n','units','source_scope','note']
with open(os.path.join(RES,'benchmark_comparison.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=bcols); w.writeheader()
    w.writerow({'record_scope':'source_reported_context','method':'DSMBind/Binding-DDG-predictor/RDE-PPI collective','metric':'Spearman rho','value':'~0.0-0.1','ci95_low':'','ci95_high':'','n':'','units':'unitless','source_scope':'cross-target paper Discussion approximation','note':'NOT a PD-1 parent-specific baseline; non-comparable context only'})
    w.writerow({'record_scope':'source_reported_context','method':'FoldX','metric':'Pearson r','value':'~0.3-0.5','ci95_low':'','ci95_high':'','n':'','units':'unitless','source_scope':'cross-target paper Discussion approximation','note':'NOT a PD-1 parent-specific baseline; non-comparable context only'})
    for pdb in ('5GGS','6XKR'):
        d=res['parents'][pdb]
        for met,key in [('Pearson r','pearson_r'),('Spearman rho','spearman_rho')]:
            ci=d['pearson_ci95'] if key=='pearson_r' else d['spearman_ci95']
            w.writerow({'record_scope':'newly_calculated','method':'GearBind BindDDG (cleaned_native_reference)','metric':f'{met} ({pdb})',
              'value':d[key],'ci95_low':ci[0],'ci95_high':ci[1],'n':d['n_evaluated'],'units':'unitless',
              'source_scope':f'original AbDesign {pdb} mutants vs same-plate normalized ELISA retention','note':'WT excluded; signed; seed 21 bootstrap 2000'})
    p=res['pooled_secondary']
    w.writerow({'record_scope':'newly_calculated_secondary','method':'GearBind BindDDG','metric':'Pooled Pearson r','value':p['pearson_r'],
      'ci95_low':p['pearson_ci95'][0],'ci95_high':p['pearson_ci95'][1],'n':p['n'],'units':'unitless',
      'source_scope':'pooled 5GGS+6XKR','note':'secondary only; not a parent-specific result'})
    w.writerow({'record_scope':'newly_calculated','method':'GearBind BindDDG','metric':'Preparation sensitivity delta r/rho',
      'value':'','ci95_low':'','ci95_high':'','n':0,'units':'unitless','source_scope':'one preparation completed',
      'note':res['preparation_sensitivity']['undefined_reason']})

# copy structures
for pdb in ('5GGS','6XKR'):
    shutil.copy2(os.path.join(SRC,'inputs/structures',f'{pdb}_VH_VL_PD1.pdb'),os.path.join(RES,'structures',f'{pdb}_VH_VL_PD1.pdb'))
for f in ('validation_results.json',):
    shutil.copy2(os.path.join(SRC,'raw',f),os.path.join(RES,'raw',f))

# run.json
run={"task_id":"task_021_abdesign_antibody_binding_retention","run_id":"run_001_subagent_20261129T105945Z",
 "workflow_id":"wf01-clean-native-gearbind","ledger_root":ROOT,
 "identity":{"target":"human PD-1 (PDCD1)","parents":{"5GGS":"pembrolizumab","6XKR":"sasanlimab"},
   "source":"ORIGINAL AbDesign (mAbs 2025; PMC12520099), dataset=AbDesign, pdb_name in {5GGS,6XKR}; AbDesign 2.0 excluded"},
 "inputs":{"mutant_panel":{"path":"@src/inputs/mutant_panel_unlabeled.csv","sha256_hash":hashlib.sha256(open(os.path.join(SRC,'inputs/mutant_panel_unlabeled.csv'),'rb').read()).hexdigest(),"rows":94},
   "frozen_panel":{"path":"@src/inputs/frozen_panel.csv","rows":94},
   "evaluator_labels":{"path":"@src/inputs/evaluator_only/labels.csv","rows":94,"joined_only_after":"@src/inputs/score_freeze_receipt.json"}},
 "preparation":"cleaned_native_reference: chains A=VH (renumbered 1..n), B=VL (renumbered 1..n), C=PD-1 antigen; one-point HCDR3 substitutions on native backbone",
 "stages":[
   {"id":"S0","operation":"acquire_and_quarantine","tool":"urllib + local quarantine"},
   {"id":"S1","operation":"identity_QC_and_complex_build","tool":"Biopython MMCIFParser/PDBParser"},
   {"id":"S2","operation":"freeze_direction_and_top10","tool":"freeze manifest"},
   {"id":"S3","operation":"score_full_panel","tool":"GearBind BindDDG (bindddg0-4.pth), gearbind_gpu env","counts":{"5GGS":51,"6XKR":43,"failed":0}},
   {"id":"S4","operation":"join_labels_and_evaluate","tool":"scipy.stats 1.13.1, bootstrap seed 21 B=2000"},
   {"id":"S5","operation":"package","tool":"local"}],
 "score_direction":"oriented_score=-raw GearBind ddG; negative raw ddG = stabilizing; frozen before label join",
 "label_isolation":"No per-variant label value was provided to scorer workers or present in frozen_scores.csv; labels joined only after score_freeze_receipt.json validated.",
 "failed_scorer_attempts":[
   {"job_id":"6b0c0f361505444128c1855f","state":"failed","reason":"chain A not found (nonstandard PDB columns)"},
   {"job_id":"6b0c477ca107027e78abbd77","state":"failed","reason":"remote StaB-ddG runner CalledProcessError"},
   {"job_id":"6b0c4c9e1505444128c189be","state":"failed","reason":"remote StaB-ddG runner CalledProcessError after PD-1 chain added"}],
 "preparation_sensitivity":"undefined (only cleaned_native_reference completed); sidechain and ABB2 tracks not executed",
 "outcome":"valid negative result: signed correlations near zero/negative per parent",
 "artifacts":{"candidates":"candidates.csv","shortlist":"shortlist.csv","sequences":"sequences.fasta","metrics":"metrics.csv",
   "benchmark_comparison":"benchmark_comparison.csv","structures":"structures/","raw":"raw/"},
 "created_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
json.dump(run,open(os.path.join(RES,'run.json'),'w'),indent=2)

# report.md
p5=res['parents']['5GGS']; p6=res['parents']['6XKR']
report=f"""# Task 021 — PD-1 pembrolizumab (5GGS) / sasanlimab (6XKR) binding retention

Run ID: run_001_subagent_20261129T105945Z. Task root: {ROOT}.

## What was done
- Retrieved the ORIGINAL AbDesign release (`datasets_mut.csv` 8,857,834 B; `datasets_wt.csv` 330,478 B) from the provider Drive and quarantined `affinity`/`affinity_type` into `inputs/evaluator_only/labels.csv` before any scorer saw the panel.
- Froze the full 94-row population: 51 5GGS + 43 6XKR, all heavy-chain single-point HCDR3 substitutions, with paired VH/VL and WT IMGT maps. All 94 passed own-parent QC; no failures/exclusions. WT excluded from every correlation and from the shortlists.
- Built cleaned native complexes per parent with A=VH (renumbered 1..n), B=VL, C=PD-1 antigen (antigen sequence identity 1.0 to source WT record).
- Primary platform scorer (`stability-binding-ddg`) failed three terminal jobs (IDs recorded in `run.json`); after a named replacement review, scoring used the locally executable GearBind BindDDG 5-checkpoint ensemble on the same frozen panel and preparation. All 94 mutants were scored.
- Scores and per-parent top-10 were frozen in `inputs/score_freeze_receipt.json` at 2026-11-29T16:18:30Z, before the evaluator-only labels were joined. Score direction: oriented = -raw GearBind ddG. No label-driven sign, hyperparameter, eligibility or winner selection; no abs(r), relogging or calibration.

## Calculated findings (signed, WT excluded)
| Parent | n | Pearson r (95% CI) | Spearman rho (95% CI) |
|---|---:|---|---|
| 5GGS / pembrolizumab | {p5['n_evaluated']} | {p5['pearson_r']:.4f} ({p5['pearson_ci95'][0]:.4f}, {p5['pearson_ci95'][1]:.4f}) | {p5['spearman_rho']:.4f} ({p5['spearman_ci95'][0]:.4f}, {p5['spearman_ci95'][1]:.4f}) |
| 6XKR / sasanlimab | {p6['n_evaluated']} | {p6['pearson_r']:.4f} ({p6['pearson_ci95'][0]:.4f}, {p6['pearson_ci95'][1]:.4f}) | {p6['spearman_rho']:.4f} ({p6['spearman_ci95'][0]:.4f}, {p6['spearman_ci95'][1]:.4f}) |

Pooled (secondary only): Pearson r = {res['pooled_secondary']['pearson_r']:.4f}, n={res['pooled_secondary']['n']}.
CIs: 2,000 bootstrap resamples, seed 21; scipy.stats 1.13.1; average-rank ties.

Preparation sensitivity (EP04) is **undefined**, not zero: only `cleaned_native_reference` was completed. The sidechain-remodelled and ABB2 tracks had no qualified compatible implementation, so no shared-mutant intersection across two preparations exists.

Top-10 per parent are in `shortlist.csv`, ranked by frozen oriented score with stable_id tie-break. The label is normalized ELISA retention, NOT Kd or binding ddG.

## Comparison scope
The benchmark reference's Spearman ~0.0–0.1 and FoldX Pearson ~0.3–0.5 are cross-target paper-wide approximations, not PD-1 parent baselines or thresholds. New parent-specific values above are the task-matched comparison. See `benchmark_comparison.csv`.

## Honest limitations
- Source label columns were necessarily present in the raw download; they were written only to the evaluator-only table and never to scorer inputs. No per-variant label value was printed to research/scorer workers.
- The local GearBind scorer is an open-source replacement after three terminal failures of the platform scorer; its ddG predictions are not AbDesign's original FoldX/DSMBind scores and are not calibrated to ELISA ratios.
- Mutant models use the native backbone with residue identity substituted; no side-chain repacking or ABB2 modelling was performed.
- These are computational rankings on released variants; no wet-lab validation is claimed.

## Artifacts
`run.json`, `candidates.csv`, `shortlist.csv`, `sequences.fasta`, `metrics.csv`, `benchmark_comparison.csv`, `structures/`, `raw/`.
"""
open(os.path.join(RES,'report.md'),'w').write(report)
print(json.dumps({'packaged':os.listdir(RES),'results_root':RES},indent=2))
