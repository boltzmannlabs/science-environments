import os, json, hashlib, csv
BASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
envroot='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
RUN='run_001_full_stack'
src=os.path.join(envroot,'src','task_011_il17a_igdesign_cdr_redesign',RUN)
res=os.path.join(envroot,'results','task_011_il17a_igdesign_cdr_redesign',RUN)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def rel(p): return os.path.relpath(p, src)

# saved_artifacts.csv + run_files.csv
arts=[]
for root,dirs,files in os.walk(src):
    for f in files:
        p=os.path.join(root,f)
        arts.append({'path':rel(p),'bytes':os.path.getsize(p),'sha256':sha(p)})
with open(os.path.join(src,'inputs/saved_artifacts.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(arts)
rfiles=[]
for root,dirs,files in os.walk(res):
    for f in files:
        p=os.path.join(root,f)
        rfiles.append({'path':os.path.relpath(p,res),'bytes':os.path.getsize(p),'sha256':sha(p)})
with open(os.path.join(src,'inputs/execution_records/run_files.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(rfiles)
print("saved_artifacts:",len(arts),"run_files:",len(rfiles))

# logs: agent_scientist_log.md + execution_summary.md (exactly two files)
open(os.path.join(src,'logs/agent_scientist_log.md'),'w').write(
"""# Chronological activity (task_011 run_001_full_stack)

- 11:19Z session start; task file, ENVIRONMENT_SPEC, READMEs, benchmark reference read; sibling family packages (013/014/015) studied.
- 11:55Z inputs downloaded and verified: Afasevikumab-IL17A.csv (SHA 71aeb844...), 6PPG.pdb.
- 12:0xZ PDB search verified 6PPG is the only deposited Afasevikumab complex (IL-17FF); contact analysis chose antigen chain F.
- 12:1xZ ledger initialized; tool catalog exported; research dispatch attempted -> provider rate limit.
- 14:2xZ complex_hlf_6ppg.pdb prepared (VH 1-123, VL 1-108, F 109 res) with sequence assertions; masks.json.
- 14:4xZ plan imported (10 stages, 5 endpoints); IgDesign HCDR3 stage executed under exclusive GPU lock (1-shot + 100 samples; released 14:47:44Z).
- 14:46-47Z AntiBMPNN HCDR3/HCDR123 submitted remotely (doc 6b05a35d..., 6b05a36d...); both succeeded; 40+40 sequences downloaded, mask-verified.
- 14:48-49Z IgDesign HCDR123 stage executed (1-shot + 100 samples).
- 14:5xZ AAR computed for both scopes; panel of 12 + native control assembled (loss/score-ordered).
- 14:58-15:05Z 13 Boltz2 jobs submitted; 4 attempts excluded (2 hand-typed payload transcription errors caught by sequence verification; 1 service-side empty PDB replaced; 1 duplicate native payload caught); corrected resubmissions verified.
- 15:5xZ all 13 structures downloaded and sequence-verified; scRMSD analysis. Native-control sanity check exposed a Kabsch rotation-order bug; corrected; all members re-scored (native control Fv 0.6316 A, consistent with family protocol scale).
- 15:5xZ benchmark_comparison.csv (41 rows), candidates/shortlist/sequences/metrics written.
- 16:0xZ ledger: remote stages validated; local generation stages remain scheduler-pending on RAM admission (blocker recorded); deliverables packaged per ENVIRONMENT_SPEC (configs/src/results).
- 16:0xZ specialist-hierarchy dispatch blocked by empty conversation snapshot (precise blocker recorded); review request packaged for next-process dispatch.
""")
open(os.path.join(src,'logs/execution_summary.md'),'w').write(
"""# Execution summary (task_011 run_001_full_stack)

Preparation: Afasevikumab VH/VL verified as exact prefixes of 6PPG chains H/L; IL-17FF antigen chain F selected by contact evidence; complex prepared and hashed.

Tools: IgDesign rev 70431eef (local, fp16 hardware adaptation, exclusive GPU lock held per stage); Boltzmann AntiBMPNN antibmpnn_020 (2 remote jobs); Boltz-2 (13 valid remote jobs, 4 excluded attempts documented).

Outputs: 202 IgDesign samples, 80 AntiBMPNN sequences, 13 evaluated Fv models, 41 benchmark-comparison rows, full deliverable bundle under results/task_011_il17a_igdesign_cdr_redesign/run_001_full_stack/.

Key numbers: HCDR3-only AAR 0.5000 (1-shot) / 0.6875 (best-of-100); HCDR123 AAR 1-shot 0.75/0.75/0.4375, best-of-100 0.875/1.000/0.6875; Boltz2 Fv scRMSD native control 0.6316 A, candidates 0.8161-1.4761 A.

Decisions: excluded corrupted/duplicate Boltz2 submissions before analysis; corrected Kabsch bug after native-control sanity failure; preserved executed generation outputs instead of duplicating GPU work under RAM pressure; recorded scheduler and specialist-dispatch blockers precisely.
""")
print("logs written (2 files)")
print(sorted(os.listdir(os.path.join(src,'logs'))))