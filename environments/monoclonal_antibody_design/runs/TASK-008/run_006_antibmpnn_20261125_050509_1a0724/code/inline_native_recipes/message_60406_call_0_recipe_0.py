from pathlib import Path
import json
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
# true ref linker check
cur=None; refseq=''
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>reference_cetuximab_scFv'): cur='ref'
    elif cur=='ref' and not l.startswith('>'): refseq+=l
print('ref linker [119:134]:',refseq[119:134],'== G4Sx3?',refseq[119:134]=='GGGGSGGGGSGGGGS')
# property analysis full structure
prop=json.loads((R1/'raw/property_analysis/output.json').read_text())
print('\nproperty_analysis keys:',list(prop.keys()))
print('s02 entry:',json.dumps(prop.get('cet_008_r1_s02'),indent=1))
print('sample entry keys for s14:',json.dumps(prop.get('cet_008_r1_s14'),indent=1))
