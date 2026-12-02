import json, shutil, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
TID = "task_005_gal3bp_glycan_aware_interface_refinement"; RID = "run_003_antibmpnn_e1matched"
src = ENV/"src"/TID/RID
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# workflow.md
(src/"workflow.md").write_text("""# run_003_antibmpnn_e1matched — workflow

WF-A: reference-derived fixed-backbone CDR refinement on the BDBV-43/Gal-3BP reference frame.

1. Generation: AntiBMPNN 40-candidate library adopted by scientific identity from terminal-Success platform job 6b001b888113790ff9a8b5d5 (identical input hash ref_rank1_clean.pdb 9c304752..., frozen masks A:26-34,52-59,98-112; B:27-32,50-52,89-97; 0 off-mask). No resubmission.
2. Arms (7): CTRL-REF (WT), CTRL-MUT1 (published control VH L58D + VL Y91D; never ranked), G3BP-F1-02/15/33/34/37 (static-composite selection fixed before any predictor output of this run).
3. Build: graft + PDBFixer full side chains + amber14 GBn2 OpenCL minimization (identical for all arms; E1 RMSD vs reference 0.40-0.60 A; 0 framework edits; 0 severe clashes).
4. Matched evaluation spine (identical operations, arms differ only in antibody sequence):
   - TC-01 fresh Multimer_Structure_Prediction 5-model ensembles (E1 retained 16/16, full 567 antigen on every arm; off-E1 modes flagged never pooled)
   - TC-02 interface chemistry (explicit-H D-H...A >=120 deg; side-chain+backbone donors/acceptors)
   - TC-03 freesasa 1.4 A + frozen Man5GlcNAc2-scale glycan proxy (chain Z element radii)
   - TC-05 Prodigy dG on the identical structure set
   - TC-04 local OpenMM 3 seeds x (0.5+1.0 ns) GBn2 per arm (21/21 replicas)
   - TC-10 local clash gate + model-agreement matrices + MolProbity measurement_only
   - TC-06/07/08 anarcii IMGT numbering, liabilities, NetsolP solubility; humanness disclosed NOT COVERED
   - optional StaB-ddG dropped with reason (tool selects its own replacement amino acids)
5. Bundle to the frozen 13-column benchmark contract; nine published anchors carried source-reported, never merged with in-house rows.

Conventions frozen in inputs/numbering_map.json and inputs/glycan_convention_v2.json (E1 = mature 202-281 paper-exact; FL = mature + 18; >=16.9 A glycan ND2-E1 heavy-atom floor).
""")
# run.yaml
(src/"run.yaml").write_text(f"""identity:
  task_id: {TID}
  run_id: {RID}
  workflow_id: wf-a-antibmpnn-fixed-backbone
state: completed_computational_run
lineage: independent run (prior environment run_001/run_002 preserved untouched; fresh-campaign artifacts used as provenance only)
config_paths:
  agent_settings: @configs/{TID}/{RID}.json
  scientific_run: @results/{TID}/{RID}/run.json
artifact_manifest: inputs/saved_artifacts.csv
""")
# code
for s in sorted((ROOT/"code").glob("*.py")):
    shutil.copy(s, src/"code"/s.name)
# inputs (frozen conventions + key inputs)
inp = src/"inputs"; inp.mkdir(exist_ok=True)
for f in ["intake_manifest.json","numbering_map.json","controls.json","glycan_convention_v2.json","conformer_set_manifest.json","md_shortlist.json","candidate_library.fasta","candidate_mutation_record.csv"]:
    shutil.copy(ROOT/"inputs"/f, inp/f)
shutil.copytree(ROOT/"inputs/glycan_conformers", inp/"glycan_conformers", dirs_exist_ok=True)
shutil.copy(ROOT/"raw/arms/ref_rank1_clean.pdb", inp/"ref_rank1_clean.pdb") if (ROOT/"raw/arms/ref_rank1_clean.pdb").exists() else shutil.copy("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb", inp/"ref_rank1_clean.pdb")
# execution records
exr = src/"inputs/execution_records"
shutil.copy(ROOT/"execution/plan.json", exr/"full_config.json")
jobs = {"multimer_ctrl_s1": "6b045803e20bc548f6f4f2d7", "multimer_ctrl_mut1": "6b0518b98e07760a3d1b0bcc", "multimer_F1-02": "6b0522cee20bc548f6f4fbb4", "multimer_F1-15": "6b052cefa74792a53542b0e9", "multimer_F1-33": "6b0532aad2a6d1483142713d", "multimer_F1-34": "6b05370c274b4c9537b258f9", "multimer_F1-37": "6b053b7e274b4c9537b2599a", "netsolp": "6b05536eb5ae2f156e63e6ae", "stabddg": "6b05549be20bc548f6f5046a", "molprobity": "6b05554a274b4c9537b25ec1", "antibmpnn_library_reuse": "6b001b888113790ff9a8b5d5", "void_submission": "6b0456d2b5ae2f156e63d473"}
json.dump(jobs, open(exr/"tool_details.json","w"), indent=1)
# saved_artifacts.csv + run_files.csv
import csv
with open(inp/"saved_artifacts.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["path","role"])
    for p, role in [("inputs/numbering_map.json","frozen numbering/E1 authority"),("inputs/glycan_convention_v2.json","frozen glycan convention"),("inputs/candidate_library.fasta","designed library"),("inputs/controls.json","control definitions"),("code/","run implementation")]:
        w.writerow([p, role])
files = []
for base in [src, ENV/"results"/TID/RID]:
    for p in sorted(base.rglob("*")):
        if p.is_file() and "execution_records" not in str(p):
            files.append([str(p.relative_to(base)), p.stat().st_size, sha(p)])
with open(exr/"run_files.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["path","bytes","sha256"]); w.writerows(files)
# logs
(src/"logs").mkdir(exist_ok=True)
(src/"logs/agent_scientist_log.md").write_text("# Chronological activity\n\n2026-11-23: research phase (5 workers via antibody-specialist-v2 hierarchy; ACCEPT-WITH-CAVEATS); plan frozen; P0 prep; library adoption; glycan conformers; arms build; CTRL-S1 PASS; tc02 chemistry.\n2026-11-24: continuation; tc02/tc03/tc05/seqq/netsolp fixes and validation; TC-01 remaining arms (7 Multimer jobs); StaB-ddG optional tier dropped (tool-selected replacements); MolProbity initially unknown then terminal Success; MD self-deadlock fix; 21/21 MD replicas + analysis; bundle assembly; environment packaging; ledger canonical-deliverable edge case recorded.\n")
(src/"logs/execution_summary.md").write_text("# Execution summary\n\n- Generation: AntiBMPNN library reused (job 6b001b888113790ff9a8b5d5; 40 candidates; 0 off-mask)\n- Arms: 7 (CTRL-REF, CTRL-MUT1 published control, 5 candidates)\n- Spine: TC-01 (7x5 AFM models), TC-02 chemistry, TC-03 SASA+glycan proxy, TC-05 Prodigy, TC-04 MD 21/21 replicas, TC-10 QC (local gates + MolProbity), TC-06/07/08 sequence quality\n- Non-coverage disclosed: humanness (EP-SEQ-04); optional StaB-ddG dropped with reason\n- Deliverables: five files at results/ (hashes in task ledger edge-case note)\n")
print("src package:", sorted(p.name for p in src.iterdir()))