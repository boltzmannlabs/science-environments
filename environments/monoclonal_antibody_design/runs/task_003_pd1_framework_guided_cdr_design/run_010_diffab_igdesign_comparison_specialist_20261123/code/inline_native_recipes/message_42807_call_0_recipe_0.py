import json, hashlib, shutil
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
inputs = root/'inputs'; inputs.mkdir(exist_ok=True)
src_fasta = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/stage0/inputs/stage0_sequences.fasta')
src_pdb   = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/stage0/stage0_complex.pdb')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
for src, dst, want in [(src_fasta, inputs/'stage0_sequences.fasta','aa5b18a97e51dcce647ec297a12b882cb4d455cda0881864ab92bc53693ea621'),
                        (src_pdb,   inputs/'stage0_complex.pdb',  'acf76ca94d8dee743692db475ed41293d993f3b4f53c60cdc04ab29d0adb2547')]:
    shutil.copyfile(src, dst)
    got = sha(dst)
    assert got == want, (dst, got)
    print('copied+verified', dst.name, got[:12])
# comparators fasta for evaluation: H965 + D12 sequences from prior campaign research (ag_run004 sequences_verified)
ag = json.loads((root/'research/antigen_context_run004.json').read_text())
comp = ag.get('comparators')
print(json.dumps(comp, indent=1)[:2000])