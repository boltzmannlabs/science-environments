import json, pathlib
p=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/code/run_controls.py')
s=p.read_text()
s=s.replace("identity['RMSD_max_A'] = max(identity.values())","identity['RMSD_max_A'] = max(v for k,v in identity.items() if k.startswith(('H','L')))")
s=s.replace("'all_candidates_share_design_fasta':len(set(inputs.values())) == 1},","'all_candidates_share_design_fasta':len(set(inputs.values())) == 1,\n     'interpretation':'Candidate output FASTAs differ because they contain designed CDRs; matched-input condition is that all runs consumed the same frozen design FASTA and antigen/checkpoint bytes, verified in plan.json and run.json'}},")
p.write_text(s)
print('patched')
