from Bio.PDB import PDBParser
p=PDBParser(QUIET=True)
s=p.get_structure("s","/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfA/generation/RSV_A/nanobody_rsva_0.pdb")
for ch in s[0]:
    print("chain", ch.id, "n_res", len([r for r in ch if r.id[0]==' ']))
# bfactors
fixed=sum(1 for r in s[0]['A'] if any(abs(a.bfactor-4.0)<1e-3 for a in r))
cdr=sum(1 for r in s[0]['A'] if any(abs(a.bfactor-2.0)<1e-3 for a in r))
print("fixed:", fixed, "cdr:", cdr)
