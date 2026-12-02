import json, shutil, hashlib, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
TID = "task_005_gal3bp_glycan_aware_interface_refinement"; RID = "run_003_antibmpnn_e1matched"
src = ENV/"src"/TID/RID; res = ENV/"results"/TID/RID

# --- results package ---
for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]:
    shutil.copy(ROOT/"results"/f, res/f)
# candidates.csv (env convention) - build from metrics
metrics = json.load(open(ROOT/"results/metrics.json"))
with open(res/"candidates.csv","w",newline="") as f:
    w = csv.writer(f)
    w.writerow(["candidate_id","role","n_mut_H","n_mut_L","contacts_le5A","E1_contacts_le5A","hbonds","prodigy_dG","rank1_iptm","md_max_irmsd_A","md_all_le5A"])
    mutrec = {}
    for r in csv.DictReader(open(ROOT/"inputs/candidate_mutation_record.csv")):
        mutrec.setdefault(r["candidate_id"], {"H":0,"L":0}); mutrec[r["candidate_id"]]["H" if r["chain"]=="VH" else "L"] += 1
    for arm, m in metrics["arms"].items():
        md = m.get("md", {})
        w.writerow([arm, "published-control" if arm=="CTRL-MUT1" else ("reference" if arm=="CTRL-REF" else "candidate"),
                    0 if arm=="CTRL-REF" else (1 if arm=="CTRL-MUT1" else mutrec.get(arm,{}).get("H",0)),
                    0 if arm=="CTRL-REF" else (1 if arm=="CTRL-MUT1" else mutrec.get(arm,{}).get("L",0)),
                    m["contacts_le5A"], m["E1_contacts_le5A"], m["hbonds"], m["prodigy_dG_kcal_mol"], m["rank1_iptm"],
                    md.get("max_irmsd_over_replicas_A"), md.get("all_replicas_within_5A")])
# sequences.fasta alias
shutil.copy(ROOT/"results/designed_sequences.fasta", res/"sequences.fasta")
# metrics.csv (env convention)
with open(res/"metrics.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["arm","metric","value","units"])
    for arm, m in metrics["arms"].items():
        for k in ["contacts_le5A","E1_contacts_le5A","hbonds","salt_bridges","severe_clashes_lt2A","rank1_iptm","sasa_E1_in_complex_A2","dsasa_E1_mean_A2","dsasa_global_sum_A2","prodigy_dG_kcal_mol"]:
            w.writerow([arm,k,m[k],""])
        if "md" in m and m["md"]:
            w.writerow([arm,"md_max_irmsd_A",m["md"]["max_irmsd_over_replicas_A"],""])
            w.writerow([arm,"md_all_replicas_le5A",m["md"]["all_replicas_within_5A"],""])
# structures + raw (selected artifacts)
(res/"structures").mkdir(exist_ok=True)
for arm in metrics["arms"]:
    shutil.copy(ROOT/f"raw/arms/{arm}_complex.pdb", res/f"structures/{arm}_complex.pdb")
rawsel = res/"raw"; rawsel.mkdir(exist_ok=True)
for rel in ["tc02_v2/summary_v2.csv","tc03_v4/summary.csv","tc05_v3/summary.csv","tc04/md_run_log.json","tc04/md_analysis.json","tc04/per_snapshot.csv","tc01/tc01_all_arms_summary.json","tc01/tc01_all_model_agreement.json","tc10/molprobity_summary.json","seqq_v3/seq_quality.json","seqq_v3/netsolp_results.csv","stabddg/stabddg_tier_note.json","ledger_edge_case_canonical_deliverables.json"]:
    dstp = rawsel/rel.split("/")[0]/rel.split("/")[1] if "/" in rel else rawsel/rel
    dstp.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT/"raw"/rel, dstp)
# run.json
runjson = {"task_id": TID, "run_id": RID, "workflow_id": "wf-a-antibmpnn-fixed-backbone",
 "status": "completed_computational_run",
 "objective": "Reference-derived fixed-backbone CDR refinement (AntiBMPNN library reused by scientific identity) evaluated on a matched paper-exact-E1 spine vs CTRL-REF and the Mut1 published control",
 "paths": {"src": f"@src/{TID}/{RID}/", "results": f"@results/{TID}/{RID}/"},
 "stages": [
  {"id":"generation","tool":"AntiBMPNN (platform)","job":"6b001b888113790ff9a8b5d5 (reused, terminal Success)","outputs":"40 candidates; 5 selected"},
  {"id":"build","tool":"PDBFixer+OpenMM GBn2","outputs":"7 full-side-chain complexes"},
  {"id":"tc01","tool":"Multimer_Structure_Prediction","jobs": metrics["provenance"]["tc01_jobs"],"outputs":"5 AFM models/arm"},
  {"id":"tc02","tool":"local geometric counter","outputs":"contacts/hbonds/sb/clashes"},
  {"id":"tc03","tool":"freesasa + frozen Man5 proxy","outputs":"SASA/dSASA"},
  {"id":"tc05","tool":"Prodigy local","outputs":"dG kcal/mol"},
  {"id":"tc04","tool":"OpenMM local","outputs":"21/21 replicas"},
  {"id":"tc10","tool":"local gates + Mol_Probity 6b05554a274b4c9537b25ec1","outputs":"QC"},
  {"id":"seqq","tool":"anarcii + Netsolp 6b05536eb5ae2f156e63e6ae","outputs":"numbering/liabilities/solubility"},
  {"id":"stabddg","tool":"stability-binding-ddg 6b05549be20bc548f6f5046a","outputs":"optional tier dropped (tool selects own replacements)"}],
 "outcome": "All feasible required endpoints computed; humanness (EP-SEQ-04) disclosed non-coverage; optional StaB-ddG tier dropped with reason; benchmark anchors carried source-reported",
 "caveats": ["predicted coordinates only", "MD protocol-incomparable to heated hMD", "glycan proxy not paper dSASA", "ledger canonical-deliverable registration edge case (see raw/ledger_edge_case...)"]}
json.dump(runjson, open(res/"run.json","w"), indent=1)
print("results package:", sorted(p.name for p in res.iterdir()))