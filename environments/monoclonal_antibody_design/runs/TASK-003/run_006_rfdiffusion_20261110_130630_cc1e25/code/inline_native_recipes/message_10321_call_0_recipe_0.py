from sci_tools import terminal
cmd='''printf '%s\n' '--- target ---'
sed -n '1,20p' /home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/PD-1/target.fasta
printf '%s\n' '--- sample fasta ---'
for f in /home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/PD-1/fasta.files/Lipustobart.fasta /home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/PD-1/fasta.files/ab_1.fasta; do echo FILE:$f; sed -n '1,8p' $f; done
printf '%s\n' '--- labels tail/count ---'
python3 -c "from collections import Counter; p='/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/PD-1/labels.txt'; x=[int(s.strip()) for s in open(p)]; print(Counter(x),len(x))"
printf '%s\n' '--- sequence counts ---'
python3 -c "from pathlib import Path; p=Path('/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/PD-1/fasta.files'); print(len(list(p.glob('*.fasta'))),len(list((p.parent/'fasta.files.positive').glob('*.fasta'))))"
'''
r=terminal(cmd,timeout=120); print(r['output'])