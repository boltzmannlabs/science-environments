from sci_tools import terminal, write_file
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"

script = '''from Bio.PDB import PDBParser
p=PDBParser(QUIET=True)
run="__RUN__"
for f in [run+"/shared/prep/scaffold_3eakA.pdb", run+"/wfA/generation_inputs/framework_3eakA_nocdr.pdb", run+"/wfA/generation/HA/nanobody_ha_0.pdb", run+"/wfA/generation/RSV_A/nanobody_rsva_0.pdb"]:
    s=p.get_structure("x",f)
    print("==== ",f.split("/")[-1])
    for c in s[0]:
        rs=list(c.get_residues())
        ids=[(r.id[1],r.get_resname()) for r in rs]
        print(" chain",c.id,"n=",len(rs),"first",ids[:5],"last",ids[-5:])
        print("   all ids:", [x[0] for x in ids])
'''.replace("__RUN__",run)
write_file("/home/boltzmann10/.sci/cache/scratch/numbering_t6.py",script)
out=terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/numbering_t6.py",timeout=120)
print(out["output"][:8000])
