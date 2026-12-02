from sci_tools import terminal
cmd = """
echo "=== humanness scripts ===";
sed -n 1,80p /home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/ImmunoSeq/eval_humanness_classification.py 2>/dev/null;
echo "=== reference collections candidates ===";
find /home/boltzmann10 -maxdepth 6 -type f \\( -iname '*.fasta' -o -iname '*.fa' -o -iname '*.csv' -o -iname '*.pkl' \\) 2>/dev/null | grep -iE 'hum|oas|ig|repertoire|9mer|human' | head -40;
echo "=== oas pkl content ===";
/home/boltzmann10/anaconda3/bin/python -c "import pickle; d=pickle.load(open('/home/boltzmann10/.boltz/mols/OAS.pkl','rb')); print(type(d), len(d) if hasattr(d,'__len__') else ''); print(str(d)[:300])" 2>&1 | head -10;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:6000])
