from sci_tools import terminal
cmd = """
echo "=== biophi package location ===";
find /home/boltzmann10/anaconda3/envs/rl_biophi -type d -name biophi 2>/dev/null | head;
find /home/boltzmann10/anaconda3/envs/rl_biophi -path '*biophi*' -name '*.py' 2>/dev/null | grep -iE 'oasis|human' | head -20;
echo "=== try import with cleared vars ===";
env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/rl_biophi/bin/python -c "import biophi; print('ok', biophi.__file__)" 2>&1 | head -5;
echo "=== subject count ===";
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,time
t=time.time()
c=sqlite3.connect('file:/home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db?mode=ro',uri=True)
print('subjects',c.execute('SELECT count(*) FROM subjects').fetchone()[0])
print('time',time.time()-t)
PY
echo "=== single 9mer query speed ===";
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,time
c=sqlite3.connect('file:/home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db?mode=ro',uri=True)
for pep in ['QVQLVESGG','GGGLVQPGG','AAAAAAAAA']:
  t=time.time()
  n=c.execute('SELECT COUNT(DISTINCT subject) FROM peptides WHERE peptide=?',(pep,)).fetchone()[0]
  print(pep,n,round(time.time()-t,3))
PY
"""
out = terminal(cmd, timeout=300)
print(out["output"][:6000])
