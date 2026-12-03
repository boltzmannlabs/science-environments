# 7eow framework is 92 residues with gaps already (CDRs removed). Our 3EAK-A scaffold with CDR spans removed = 127-32=95 framework residues.
# PPIFlow's internal rmsd_framework used calc_rmsd on the FILTERED pdb (bfactor>=4 = fixed framework residues) vs framework pdb -> equal CA counts by construction.
# Verify: sample's fixed residues (bfactor 4) count == 92 for 7eow case.
from Bio.PDB import PDBParser
p=PDBParser(QUIET=True)
s=p.get_structure("s","/home/boltzmann10/APRIL_EXPERIMENTATION/april_pipeline/03_ppiflow_runs/smoke_nanobody_live/smoke_nanobody_live_0.pdb")
fixed=[r for r in s[0]["A"] if any(abs(a.bfactor-4.0)<1e-3 for a in r)]
cdr=[r for r in s[0]["A"] if any(abs(a.bfactor-2.0)<1e-3 for a in r)]
print("fixed framework residues in sample:", len(fixed), "cdr residues:", len(cdr), "total:", len(fixed)+len(cdr))
