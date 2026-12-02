import json, hashlib, datetime, csv
from pathlib import Path
ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
TID = 'task_003_pd1_framework_guided_cdr_design'; RID = 'run_004_diffab_igdesign_comparison'
R = ENV/'results'/TID/RID
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
metrics = json.load(open(R/'metrics.json'))
sel = metrics['selection']
run_json = {
 "run_id": RID, "task_id": TID, "workflow_id": "G1_diffab_vs_igdesign_matched",
 "paths": {"src": f"src/{TID}/{RID}", "results": f"results/{TID}/{RID}"},
 "objective": "Matched two-arm comparison of DiffAb codesign vs IgDesign fp16 CDR-H3/L3 redesign on the frozen stage-0 humanized framework/PD-1 pose, with H965 and D12 as matched in-stack comparators.",
 "preparation": {
   "inputs": [
     {"name":"stage0_sequences.fasta","sha256":"aa5b18a97e51dcce647ec297a12b882cb4d455cda0881864ab92bc53693ea621","role":"framework+target (IGHV3-23*01+IGHJ4*02 / IGKV1-5*01+IGKJ1*01; PD-1 Q15116 25-150, UniProt-canonical C93)"},
     {"name":"stage0_complex.pdb","sha256":"acf76ca94d8dee743692db475ed41293d993f3b4f53c60cdc04ab29d0adb2547","role":"conditioning pose (Protenix seed_101/sample_0)"}],
   "editable_scope": "CDR-H3 H99-107 (7-18) + CDR-L3 L89-98 (9-11); framework byte-protected; comparators never candidates"},
 "stages": [
   {"id":"D1","tool":"DiffAb design_pdb.py codesign_multicdrs [H_CDR3,L_CDR3]","version":"ckpt 692113b6d48810933237a200be51ea5593d8715b25ee31291e194c5dd236ed06","seed":20261123,"samples":32,"outputs":["raw/diffab_w3_collect.json"]},
   {"id":"D2","tool":"IgDesign ESM-2 3B LMDesign fp16 (antigen-conditioned)","version":"ckpt 7aa8977851f6e184628a10b18417b5f53cd98be0b124c57745acc6b282c1a163","seeds":"2000-2031","samples":32,"outputs":["raw/igdesign_w2_samples_raw.csv"]},
   {"id":"C1","tool":"ANARCI kabat+chothia + frozen gate recipe","version":"recipes a1e3bef3/14d416c8 (rebased, diffs archived)","outputs":["raw/../inputs/ev_gateseq.csv"]},
   {"id":"E1","tool":"Protenix pred (sequence-only rediffusion)","version":"weights 2b7d5a8b30494514fc47fd2271a16260528cdba170ba09cc112fdecd8f85ec04","seed":101,"samples_per_seed":5,"records":48,"outputs":["raw/ev_protenix_scores.csv"]},
   {"id":"S1","tool":"pre-registered deterministic selection (dual-cap readings)","freeze_utc":"2026-11-23T18:54:26Z","outputs":["raw/ev_select_report_run004.json"]},
   {"id":"E4","tool":"Protenix pred refinement","seeds":[101,102,103],"samples_per_seed":5,"records":10,"outputs":["raw/ev_refine_scores.csv"]},
   {"id":"E5","tool":"Boltz2 concordance","version":"ckpt 090e82ac8c92f5e943fa1b39e7410a44027bea7243c0bbb3caa67a77fc1428e1","seed":37,"samples":1,"records":10,"outputs":["raw/ev_boltz2_summary.json"]},
   {"id":"R1","tool":"C9 label-guard bundle assembler","version":"run004-v1","outputs":["designed_sequences.fasta","metrics.json","benchmark_comparison.csv","report.md","shortlist.csv"]}],
 "parameters": {"shared": {"gpu_lock":"/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock","model":"glm-5.3"},
   "metrics": {"epitope_mask":"26 residues F63..I134 (4ZQK PD-1:PD-L1 CA<10A; construct i=UniProt-24)","concordance":"pairwise sign-agreement, never averaged"}},
 "records": {"generated":64,"unique":62,"gate_pass":55,"gate_fail":7,"evaluated":48,"shortlist_strict_cap":8,"shortlist_cap_then_fill":10},
 "outcome": {
   "arm_medians_screen_ipTM": {"diffab":0.6357,"igdesign":0.7046},
   "comparators_within_run": {"H965":{"best_iptm":0.6501,"epitope_overlap":0.0769,"boltz2_iptm":0.7502},"D12":{"best_iptm":0.6154,"epitope_overlap":0.0385,"boltz2_iptm":0.8512}},
   "above_comparator_ipTM": {"above_H965":"33/46 evaluated","above_D12":"43/46 evaluated"},
   "refinement_best_of_15_range":"0.65-0.8236 (8/8 shortlist above matched H965 0.6537)",
   "boltz2_concordance": {"global_iptm_fraction":0.4286,"ab_ag_pair_fraction":0.5,"interpretation":"discordant; preserved, not averaged; Boltz2 reorders comparators"},
   "published_endpoints_framing":"source_reported only; computed counterparts not_evaluated"},
 "limitations": ["no KD/blockade/AUROC/AAR for any run_004 candidate","S1 invalidate->v2 chain after E5 boltz2 column annotation (membership/ranks/freeze-ts unchanged; archived)","receipt back-fills annotated (direct launches; plan lacks gpu_mb)","ledger required_outputs directory-literal formal defect (files carry validated evidence)","26-res mask consumed as internally consistent verified list; fresh 4ZQK CA<10A recomputation not performed"],
 "artifact_sha256": {p.name: sha(p) for p in sorted(R.iterdir()) if p.is_file()},
 "generated_utc": now,
}
(R/'run.json').write_text(json.dumps(run_json, indent=1)+'\n')
# update run.yaml config sha
S = ENV/'src'/TID/RID
ry = (S/'run.yaml').read_text().replace('PENDING_RESULTS_RUN_JSON', sha(R/'run.json'))
(S/'run.yaml').write_text(ry)
print('run.json written', sha(R/'run.json')[:16], '; run.yaml updated')