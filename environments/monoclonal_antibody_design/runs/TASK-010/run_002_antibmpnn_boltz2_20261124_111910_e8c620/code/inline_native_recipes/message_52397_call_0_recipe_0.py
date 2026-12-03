# prep script used system python3 (no torch safe globals). Point prep to struct-filter python.
p='code/W2_S2_boltz2_prediction.sh'
s=open(p).read()
s=s.replace('  python3 - "$ROOT" "$CID" "$OUT" <<','  /home/boltzmann10/anaconda3/envs/struct-filter/bin/python - "$ROOT" "$CID" "$OUT" <<')
open(p,'w').write(s)
print('prep interpreter fixed')
