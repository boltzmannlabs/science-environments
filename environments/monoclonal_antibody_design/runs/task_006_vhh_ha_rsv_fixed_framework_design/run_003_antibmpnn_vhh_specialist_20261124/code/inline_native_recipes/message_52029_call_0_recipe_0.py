# measure framework RMSD of smoke sample vs its 7eow framework (all CA incl CDRs virtual)
from Bio.PDB import PDBParser, Superimposer
p=PDBParser(QUIET=True)
s=p.get_structure("s","/home/boltzmann10/APRIL_EXPERIMENTATION/april_pipeline/03_ppiflow_runs/smoke_nanobody_live/smoke_nanobody_live_0.pdb")
f=p.get_structure("f","/home/boltzmann10/agent_sci_boltpro_errors_tools/PPIFlow/Framework/7eow_nanobody_framework.pdb")
ca_s=[a for a in s[0]["A"].get_atoms() if a.id=="CA"]
ca_f=[a for a in f[0]["A"].get_atoms() if a.id=="CA"]
print("sample CA:", len(ca_s), "framework CA:", len(ca_f))
# framework includes its own CDRs? count residues
res_f=[r for r in f[0]["A"] if r.id[0]==" "]
print("framework residues:", len(res_f))
