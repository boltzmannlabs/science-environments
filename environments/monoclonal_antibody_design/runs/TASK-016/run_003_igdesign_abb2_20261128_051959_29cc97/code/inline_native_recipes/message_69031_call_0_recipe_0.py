import json,hashlib,os
from pathlib import Path
R=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z')
rows=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and '.execution' not in p.parts:
  rows.append({'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(R/'inputs/execution_records/run_files.csv').write_text('path,bytes,sha256\n'+''.join(f"{r['path']},{r['bytes']},{r['sha256']}\n" for r in rows))
summary='''# Execution summary — task_016_tslp_igdesign_cdr_redesign / run_001_subagent_20261128T051639Z

## Scientific work
IgDesign @70431eef (LM-Design + IgMPNN, ACVR2B-holdout checkpoints) generated 100 samples per declared scope (HCDR3-only and HCDR123), seed 0, 10 decoding orders x 10 PMpNN x 1 LM, temperatures 0.5/0.5, light chain and TSLP antigen conditioned. 200 mask-compliant candidates; zero protected-region edits. Top-5 per scope by total independent CE after CDR-string dedup plus native control = 11 paired Fv sequences.
All 11 Fv sequences were predicted with ABB2, ABB3, ABB3-LM and ESMFold (44 structures). scRMSD used Kabsch C-alpha superposition over 230 Fv atoms vs 5J13 crystal Fv with region CA RMSD (HCDR1/2/3/123/Fv, Angstrom); all 44 scored with zero errors. HCDR123 AAR: 1-shot 0.761, best-of-100 max mean 0.806. Native control reproduced published ESMFold HCDR3/HCDR123/Fv within 0.07-0.08 A; 8 comparison rows supports_match, 12 protocol_difference, 2 new AAR measurements with no released reference.
WF-B predictor-self-reference diagnostic computed for all four predictors and explicitly labelled non-comparable to released crystal values.

## Handoffs
Research: antibody-specialist-v2 sa-0-3b7af454 -> coordinator sa-0-61e9988c -> five leaves (antigen sa-0-bff66b12, scout sa-1-43fd03ec, workflow scientist sa-0-de78b615, benchmark analyst sa-2-2030ffbb, evidence reviewer preflight sa-0-dea59e68). Final result review: leaf sa-0-7baf3ce6 -> coordinator sa-0-e00b64da -> specialist sa-0-6beea458. All 60 research findings and 13 review findings dispositioned.

## Verification
ledger check-complete = complete=true; controller.closure = complete=true, no issues; 14 review artifact hashes verified; review record hash 24791362cdefd1ff5fceea0b1c69568bd04b4d111336c88267f7781484c8d2c2. Shared GPU/RAM locks honored; sibling jobs never evicted; multiple startup retries preserved as failed stage attempts with versioned replacements.

## Limitations
ABB2 rank-0 unrefined (no OpenMM); ESMFold 3B rather than unhosted esmif1-era 650M; single seed; no released AAR reference; published positive-control values remain source-reported context. Computational compatibility only, no experimental affinity/function measured.
'''
(R/'logs/execution_summary.md').write_text(summary)
print('manifest rows',len(rows))
