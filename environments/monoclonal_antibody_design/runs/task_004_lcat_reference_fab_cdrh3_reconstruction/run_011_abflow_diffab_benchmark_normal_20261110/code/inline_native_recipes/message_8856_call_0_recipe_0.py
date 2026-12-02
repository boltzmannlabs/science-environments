from pathlib import Path
import hashlib, json, os
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks=['task_002_pdl1_epitope_targeted_scfv_design','task_003_pd1_framework_guided_cdr_design','task_004_lcat_reference_fab_cdrh3_reconstruction','task_005_gal3bp_glycan_aware_interface_refinement']
for t in tasks:
    print('\n###',t)
    for side in ['src','results']:
        root=base/side/t
        print(side, 'exists=',root.exists())
        if root.exists():
            files=[]
            for p in root.rglob('*'):
                if p.is_file():
                    files.append((str(p.relative_to(root)),p.stat().st_size))
            print('files',len(files))
            for rel,size in files[:80]: print(f'  {rel} [{size}]')
            if len(files)>80: print('  ...')
            for name in ['provenance.json','README.md','execution.md','metrics.json']:
                matches=list(root.rglob(name))
                for m in matches[:5]:
                    try:
                        d=json.loads(m.read_text()) if m.suffix=='.json' else None
                        print('json',m.relative_to(root), list(d.keys())[:10] if isinstance(d,dict) else '')
                    except Exception as e: print('parse-error',m.relative_to(root),str(e))
