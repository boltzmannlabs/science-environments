from sci_tools import terminal
cmd='''sed -n '1,340p' /home/boltzmann10/.sci/cache/scratch/tfold_repo/projects/tfold_ag/gen_icf_feat.py
printf '%s\n' '--- design dataset counts ---'
python3 -c "from pathlib import Path; base=Path('/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set'); [(print(n,'ids',sum(1 for _ in open(base/n/'prot_ids.txt')),'fasta',len(list((base/n/'fasta.files').glob('*.fasta'))),'design',len(list((base/n/'fasta.files.design').glob('*.fasta'))),'msa',len(list((base/n/'msa.files').glob('*.a3m'))),'pdb',len(list((base/n/'pdb.files.native').glob('*.pdb'))))) for n in ['SAbDab-22H2-DesignAb','SAbDab-22H2-AbAg']]"
'''
r=terminal(cmd,timeout=120); print(r['output'])