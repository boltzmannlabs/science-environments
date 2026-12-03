import os, json, hashlib
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=f"{E}/src/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign"
os.makedirs(f"{R}/code",exist_ok=True); os.makedirs(f"{R}/inputs",exist_ok=True); os.makedirs(f"{R}/logs",exist_ok=True)
os.makedirs(f"{E}/results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/structures",exist_ok=True)
os.makedirs(f"{E}/results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/raw",exist_ok=True)
# copy wrapper + inputs
import shutil
shutil.copy("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/code/run_igdesign_mmap.py", f"{R}/code/")
shutil.copy("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb", f"{R}/inputs/")
shutil.copy("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/prep_igdesign_input.py", f"{R}/code/")
shutil.copy("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_preflight.py", f"{R}/code/")
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# ref sequences fasta
VH="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
VL="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
open(f"{R}/inputs/ref_sequences.fasta","w").write(f">BDBV43_VH\n{VH}\n>BDBV43_VL\n{VL}\n")
# CDR positions json (0-based, verified through igdesign's own annotate path)
cdr={"scheme":"igdesign annotate_chain (ANARCI IMGT) on full VH; positions are 0-based indices (dataset verified no truncation)",
 "vh_cdr1_0based":[24,33],"vh_cdr2_0based":[50,58],"vh_cdr3_0based":[96,111],
 "note":"cdr1 24-33 (VH 1-based 25-34), cdr2 50-58, cdr3 96-111 (includes conserved C at 96? NO: C96 is framework; cdr3 starts 97 1-based)"}
json.dump(cdr,open(f"{R}/inputs/igdesign_cdr_positions.json","w"),indent=1)
# sampling config yaml (for predict.py via wrapper)
yaml_cfg=f"""# IgDesign config: task_005 run_002 heavy-CDR123 codesign on BDBV-43/Gal-3BP reference complex
structure_path: "{R}/inputs/igdesign_input_complex.pdb"
lmdesign_checkpoint: "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt"
pmpnn_checkpoint: "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igmpnn_acvr2b_holdout.ckpt"
save_path: "/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_results.csv"

region_order: ["hcdr1", "hcdr2", "hcdr3"]

lmdesign_num_decoding_orders: 10
lmdesign_num_pmpnn_seqs: 10
lmdesign_num_lm_seqs: 1  # 100 samples
lmdesign_pmpnn_logit_temperature: 0.5
lmdesign_output_logit_temperature: 0.5

independent_loss: true
condition_on_light_chain: true
condition_on_antigen: true
predict_light_chain: false
batch_size: 1
num_batches: 1
random_seed: 0
epitope_idxs_or_all: all
antigen_chain_id: "C"
heavy_chain_id: "A"
light_chain_id: "B"

regions:
  hcdr1:
    positions: [24, 25, 26, 27, 28, 29, 30, 31, 32, 33]
    chain: "heavy"
  hcdr2:
    positions: [50, 51, 52, 53, 54, 55, 56, 57, 58]
    chain: "heavy"
  hcdr3:
    positions: [96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111]
    chain: "heavy"
"""
open(f"{R}/inputs/hcdr123_gal3bp.yaml","w").write(yaml_cfg)
print("run_002 package staged")
print("inputs:", os.listdir(f"{R}/inputs"))
print("code:", os.listdir(f"{R}/code"))