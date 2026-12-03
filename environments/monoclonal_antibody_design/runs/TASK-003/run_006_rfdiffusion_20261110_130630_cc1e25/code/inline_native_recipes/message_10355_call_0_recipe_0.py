from sci_tools import terminal
cmd='''find /home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/SAbDab-22H2-DesignAb/fasta.files.design -type f | wc -l
f=$(find /home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/SAbDab-22H2-DesignAb/fasta.files.design/cdr-h3 -type f | head -1)
echo FILE:$f
sed -n '1,12p' "$f"
echo '--- one H1 ---'
f=$(find /home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/SAbDab-22H2-DesignAb/fasta.files.design/cdr-h1 -type f | head -1)
sed -n '1,12p' "$f"
'''
r=terminal(cmd,timeout=120); print(r['output'])