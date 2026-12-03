from sci_tools import terminal
cmd="sed -n '1,340p' /home/boltzmann10/.sci/cache/scratch/tfold_repo/projects/tfold_ag/gen_icf_feat.py; printf '%s\n' '--- design dataset counts ---'; python3 - <<'PY'
from pathlib import Path
base=Path('/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set')
for n in ['SAbDab-22H2-DesignAb','SAbDab-22H2-AbAg']:
 p=base/n
 print(n,'ids',sum(1 for _ in open(p/'prot_ids.txt')),'fasta',len(list((p/'fasta.files').glob('*.fasta'))),'design',len(list((p/'fasta.files.design').glob('*.fasta'))),'msa',len(list((p/'msa.files').glob('*.a3m'))),'pdb',len(list((p/'pdb.files.native').glob('*.pdb'))))
 print('ids first/last',open(p/'prot_ids.txt').read().splitlines()[:3],open(p/'prot_ids.txt').read().splitlines()[-3:])
PY"
r=terminal(cmd,timeout=120); print(r['output'])