from sci_tools import terminal
import hashlib, json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
RUN=ROOT/"run_001_huj3_cdr_fixed_framework_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# Required inputs (absolute, outside root for task file; inside root for artifacts)
task_file="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design.md"
parent_seq=str(RUN/"01_preparation/parent.fasta")
predecl=str(RUN/"01_preparation/predeclaration.json")
freeze=str(RUN/"01_preparation/freeze_gate.json")
frozen=str(RUN/"01_preparation/frozen_parent_model.pdb")
genman=str(RUN/"02_generation/generation_manifest.json")

# Stage outputs
validity=str(RUN/"03_validity/validity_report.json")
selmeta=str(RUN/"03_validity/selection_metadata.json")
predcsv=str(RUN/"04_properties/property_predictions.csv")
rawparent=str(RUN/"04_properties/raw/parent_pd.json")
rawcand=str(RUN/"04_properties/raw/candidate_pd.jsonl")
rawall=str(RUN/"04_properties/raw/raw_pd.json")
RES=ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
bundle={
 "fasta":str(RES/"designed_sequences.fasta"),
 "pred":str(RES/"property_predictions.csv"),
 "metrics":str(RES/"metrics.json"),
 "short":str(RES/"shortlist.csv"),
 "report":str(RES/"report.md"),
 "bench":str(RES/"benchmark_comparison.csv"),
 "runjson":str(RES/"run.json"),
}
def inp(path,**extra): return {"path":path,"sha256":sha(path),**extra}
def out(path): return {"path":Path(path).relative_to(ROOT).as_posix()}

# endpoints: 3 properties, each with frozen definition identical in evidence
EP_DEF_PD1={"metric":"residue-volume descriptor PD1","region":"S1 CDR1 26-33; S2 CDR3 mask {97,101,103,104,105,106}; S3 CDR3 94-110; S4 whole 1-121",
 "protocol":"peptides 0.5.0 Peptide(segment).physical_descriptors().pd1, arithmetic mean over exact segment; signed PCA descriptor, not geometric volume"}
EP_DEF_PD2={"metric":"hydrophilicity descriptor PD2","region":"same scopes S1/S2/S3/S4",
 "protocol":"peptides 0.5.0 Peptide(segment).physical_descriptors().pd2, arithmetic mean; signed PCA descriptor, not Kyte-Doolittle"}
EP_DEF_PD3={"metric":"net charge PD3","region":"same scopes S1/S2/S3/S4",
 "protocol":"peptides 0.5.0 Peptide(segment).charge(pH=7.4,pKscale='Lehninger'), termini charged, elementary-charge units; identical for parent and candidates"}
eps=[{"id":eid,"required":True,"definition":defn,"control_id":"fresh_parent_in_batch"} for eid,defn in
     [("PD1_volume",EP_DEF_PD1),("PD2_hydrophilicity",EP_DEF_PD2),("PD3_charge",EP_DEF_PD3)]]

plan={"workflows":[{"id":"wf_fixed_framework","objective":"Generate constrained CDR variants on the frozen huJ3 parent backbone and compare three physicochemical descriptors against a freshly recomputed parent under matched conditions."}],
 "endpoints":eps,
 "stages":[
  {"id":"S1_prepare","workflow":"wf_fixed_framework","operation":"input preparation and freeze gate","tool":"Boltz-2 2.2.1","version":"boltz2_conf.ckpt","parameters":{"single_sequence":True,"recycling_steps":3},
   "inputs":[inp(task_file),inp(parent_seq),inp(predecl)],"depends_on":[],
   "outputs":[out(freeze),out(frozen),out(predecl)],"required_endpoints":[],"kind":"manual"},
  {"id":"S2_generate","workflow":"wf_fixed_framework","operation":"constrained CDR generation on frozen backbone","tool":"AntiBMPNN antibmpnn_020 + vanilla ProteinMPNN v_48_020","version":"local checkpoints",
   "parameters":{"num_seq_per_target":1000,"batch_size":10,"sampling_temp":0.1,"backbone_noise":0.0,"seed":37},
   "inputs":[inp(frozen),inp(genman)],"depends_on":["S1_prepare"],
   "outputs":[{"path":"02_generation/g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa"},
              {"path":"02_generation/g2_cdr3_pmpnn/seqs/frozen_parent_model.fa"},
              {"path":"02_generation/g3_cdr3_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa"}],
   "required_endpoints":[],"kind":"manual"},
  {"id":"S3_validity","workflow":"wf_fixed_framework","operation":"design validity gate","tool":"compute_properties.py","version":"sha256:"+sha(RUN/"04_properties/compute_properties.py"),
   "parameters":{"length":121,"protected_98_100":"STY","framework":"byte-identity outside mask","dedupe":True},
   "inputs":[{"from_stage":"S2_generate","path":str(Path(g1))} if False else inp(g1),inp(g2),inp(g3),inp(parent_seq)],"depends_on":["S2_generate"],
   "outputs":[out(validity)],"required_endpoints":[],"kind":"manual"},
  {"id":"S4_properties","workflow":"wf_fixed_framework","operation":"three physicochemical descriptor predictions","tool":"peptides","version":"0.5.0",
   "parameters":{"pH":7.4,"pKscale":"Lehninger","termini":"charged","aggregation":"arithmetic mean over segment"},
   "inputs":[{"from_stage":"S3_validity","path":"03_validity/validity_report.json"},inp(parent_seq)],
   "depends_on":["S3_validity"],
   "outputs":[out(predcsv),out(rawparent),out(rawcand),out(rawall)],
   "required_endpoints":["PD1_volume","PD2_hydrophilicity","PD3_charge"],"kind":"manual"},
  {"id":"S5_selection","workflow":"wf_fixed_framework","operation":"predeclared minimal-perturbation selection","tool":"compute_properties.py","version":"sha256:"+sha(RUN/"04_properties/compute_properties.py"),
   "parameters":{"rule":"mean rank of ascending |dPD1|,|dPD2|,|dPD3|; ties fewer subs then generation order","selection_scope":{"G1":"S1","G2":"S3","G3":"S3"},"top_n":5},
   "inputs":[{"from_stage":"S4_properties","path":"04_properties/property_predictions.csv"}],"depends_on":["S4_properties"],
   "outputs":[out(selmeta),out(bundle["short"])],"required_endpoints":[],"kind":"manual"},
  {"id":"S6_report","workflow":"wf_fixed_framework","operation":"bundle assembly and benchmark juxtaposition","tool":"markdown/csv","version":"run_001",
   "parameters":{"benchmark":"juxtaposition only","no_claimed_improvement":True},
   "inputs":[{"from_stage":"S4_properties","path":"04_properties/property_predictions.csv"},{"from_stage":"S5_selection","path":Path(bundle["short"]).relative_to(ROOT).as_posix()}],
   "depends_on":["S4_properties","S5_selection"],
   "outputs":[out(bundle["fasta"]),out(bundle["pred"]),out(bundle["metrics"]),out(bundle["report"]),out(bundle["bench"]),out(bundle["runjson"])],
   "required_endpoints":[],"kind":"manual"},
 ]
}
open(str(ROOT/"execution_plan.json"),"w").write(json.dumps(plan,indent=1)+"\n")
print("plan written", len(plan["stages"]), "stages")
