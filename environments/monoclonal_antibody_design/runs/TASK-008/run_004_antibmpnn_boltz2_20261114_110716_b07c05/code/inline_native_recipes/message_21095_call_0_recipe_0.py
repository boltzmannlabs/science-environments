p='code/mpnn_score.sh'
s=open(p).read()
s=s.replace('    --folder_with_pdbs_path "$RUN/inputs/mpnn_in/$name" \\','    --pdb_path "$pdb" \\')
s=s.replace('  mkdir -p "$RUN/inputs/mpnn_in/$name"\n  cp "$pdb" "$RUN/inputs/mpnn_in/$name/"\n','')
open(p,'w').write(s)
