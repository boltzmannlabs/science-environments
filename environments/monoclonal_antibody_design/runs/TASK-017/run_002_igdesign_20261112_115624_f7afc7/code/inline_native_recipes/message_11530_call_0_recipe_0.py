from sci_tools import terminal
out = terminal("""cd /home/boltzmann10/.sci/cache/scratch/tnfrsf9
echo '================ 6MI2 ================'
/home/boltzmann10/anaconda3/bin/python parse_pdb.py 6MI2.pdb A,B
echo '================ 6A3W ================'
/home/boltzmann10/anaconda3/bin/python parse_pdb.py 6A3W.pdb A,B""")
print(out["output"][:4000])
