import re
p='code/mpnn_score.sh'
s=open(p).read()
s=s.replace('    --chain_list "A" \\\n','')
s=s.replace('    --position_list "$RUN/inputs/empty_fixed.csv" \\\n','')
open(p,'w').write(s)
