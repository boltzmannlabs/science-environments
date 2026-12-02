import hashlib, json, datetime
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
man = {
 "node": "G1.P0 input freeze (run_004)",
 "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
 "inputs": [
  {"path": str(root/'inputs/stage0_sequences.fasta'), "sha256": sha(root/'inputs/stage0_sequences.fasta'),
   "role": "framework+target (IGHV3-23*01+IGHJ4*02 / IGKV1-5*01+IGKJ1*01 + PD-1 Q15116 25-150; UniProt-canonical C93)", "source": "fresh_mab_campaign_20261120T071458Z task_003 stage0 (byte-identical copy)"},
  {"path": str(root/'inputs/stage0_complex.pdb'), "sha256": sha(root/'inputs/stage0_complex.pdb'),
   "role": "conditioning complex (Protenix seed_101/sample_0, chains H/L/A)", "source": "fresh_mab_campaign_20261120T071458Z task_003 stage0"},
  {"path": str(root/'research/sources/derived_sequences_and_analysis.json'), "sha256": sha(root/'research/sources/derived_sequences_and_analysis.json'),
   "role": "framework_table1 + H965/D12 comparator sequences", "source": "prior campaign research/sources (H965 locator corrected to Supplementary Table 7 in downstream records)"},
  {"path": str(root/'runs/W3/inputs/prep_stage0_complex_chothia.pdb'), "sha256": sha(root/'runs/W3/inputs/prep_stage0_complex_chothia.pdb'),
   "role": "full Chothia construct for w3 framework check", "source": "prior campaign W3 inputs"},
 ],
 "c93_wording": "UniProt-canonical C93; 4ZQK observed SER93 is a crystal-construct artifact, not transferred (COND-4)",
 "seeds": {"diffab": 20261123, "igdesign": "2000..2031"},
 "lock": "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock (adopted as single heavy-GPU lock, COND-1)",
 "h965_locator": "Supplementary Table 7 (COND-8)",
 "frozen_inputs_verified": True,
}
(root/'inputs/input_manifest.json').write_text(json.dumps(man, indent=2)+'\n')
print(json.dumps(man, indent=1))