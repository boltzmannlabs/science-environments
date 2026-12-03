from sci_tools import terminal
out = terminal("""cd /home/boltzmann10/.sci/cache/scratch/tnfrsf9
grep -m3 '^ATOM' 6MI2.pdb | cat -A | head -3
echo '---with indices---'
python3 -c "
line=open('6MI2.pdb').readlines()
for l in line:
    if l.startswith('ATOM'):
        l=l.rstrip()
        print(repr(l[:54]))
        print('chain[21]=',repr(l[21]), 'resseq[22:26]=',repr(l[22:26]), 'resname[17:20]=',repr(l[17:20]))
        break
"
""")
print(out["output"][:2000])
