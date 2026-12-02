from pathlib import Path
import subprocess
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s05_interface_chem.py"
t = p.read_text()
old = '''DONOR = {"ARG":{"NE","NH1","NH2"}, "LYS":{"NZ"}, "ASN":{"ND2"}, "GLN":{"NE2"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}}
ACCEPT = {"ASP":{"OD1","OD2"}, "GLU":{"OE1","OE2"}, "ASN":{"OD1"}, "GLN":{"OE1"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}, "MET":{"SD"}}'''
new = '''# donors/acceptors: side-chain AND backbone (amide N donor; carbonyl O acceptor) - standard definition;
# PRO N is not a donor (no H). Backbone inclusion is part of the frozen counting string.
_BACKBONE = {"ALA","ARG","ASN","ASP","CYS","GLN","GLU","GLY","HIS","ILE","LEU","LYS","MET","PHE","SER","THR","TRP","TYR","VAL"}
DONOR = {"ARG":{"NE","NH1","NH2"}, "LYS":{"NZ"}, "ASN":{"ND2"}, "GLN":{"NE2"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}}
ACCEPT = {"ASP":{"OD1","OD2"}, "GLU":{"OE1","OE2"}, "ASN":{"OD1"}, "GLN":{"OE1"}, "HIS":{"ND1","NE2"}, "SER":{"OG"}, "THR":{"OG1"}, "TYR":{"OH"}, "TRP":{"NE1"}, "MET":{"SD"}}
for _r in _BACKBONE:
    DONOR.setdefault(_r, set()).add("N"); ACCEPT.setdefault(_r, set()).add("O")'''
assert old in t
t = t.replace(old, new)
t = t.replace('COUNTING = ("contacts: Fv(A,B)-antigen(C) heavy-atom pairs <=5.0 A; hbonds: D-A <=3.5 A with angle >=120 deg (heavy-atom proxy); "',
              'COUNTING = ("contacts: Fv(A,B)-antigen(C) heavy-atom pairs <=5.0 A; hbonds: D-A <=3.5 A, H-A <=3.5 A, D-H-A angle >=120 deg with explicit PDBFixer hydrogens; donors/acceptors include side-chain and backbone amide N / carbonyl O (PRO N excluded); "')
t = t.replace('  hbonds       = donor-acceptor heavy-atom pairs <= 3.5 A with D-H...A angle >= 120 deg\n                 (hydrogens are not present in built files; donor/acceptor chemistry assigned\n                  from residue chemistry; angle test uses the heavy-atom D-A vector against the\n                  candidate donor\'s attached heavy atom as H-position proxy -> strict geometric\n                  definition, undercounts vs PLIP-style analysis; labeled as such)',
              '  hbonds       = donor-acceptor heavy-atom pairs <= 3.5 A with explicit-hydrogen D-H...A angle >= 120 deg\n                 (hydrogens placed by PDBFixer pH 7.0 in-memory; side-chain AND backbone donors/acceptors; PRO N excluded)\n                 - local geometric reimplementation, not PLIP; counting string written into every row')
p.write_text(t)
import ast; ast.parse(t); print("backbone donors/acceptors added; counting string updated")
test = t.replace('for arm in man["arms"]:', 'for arm in ["CTRL-REF","CTRL-MUT1","G3BP-F1-02"]:')
test = test.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', f'ROOT = "{ROOT}"')
Path("/home/boltzmann10/.sci/cache/scratch/test_s05.py").write_text(test)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/test_s05.py"], capture_output=True, text=True, timeout=900)
print("EXIT", r.returncode); print(r.stdout[-500:]); print("ERR", r.stderr[-600:])