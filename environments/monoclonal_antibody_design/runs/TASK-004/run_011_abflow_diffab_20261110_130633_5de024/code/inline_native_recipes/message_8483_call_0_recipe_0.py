import csv, json, pathlib, py_compile, sys
base=pathlib.Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
src=base/'src/task_004_lcat_reference_fab_cdrh3_reconstruction'
res=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction'
bench=base/'benchmark/monoclonal_antibody_design/task_004_lcat_reference_fab_cdrh3_reconstruction'
checks={}
with open(res/'candidates.csv', newline='') as f:
    rows=list(csv.DictReader(f))
checks['candidates_csv_rows']=len(rows)
checks['candidate_ids_unique']=len({r['candidate_id'] for r in rows})==len(rows)
checks['candidate_structure_paths_exist']=all((res/r['structure_file']).exists() for r in rows if r['structure_file'])
with open(src/'runs/20261111_lcat_cdrh3_multworkflow/provenance.json') as f: json.load(f)
with open(src/'runs/20261111_lcat_cdrh3_multworkflow/configs/workflow_config.yaml') as f: assert 'task_id:' in f.read()
checks['provenance_json_parses']=True
checks['code_python_syntax']=True
for p in (src/'code').rglob('*.py'):
    try: py_compile.compile(str(p), doraise=True)
    except Exception as e:
        checks['code_python_syntax']=False; print('SYNTAX_FAIL',p,e)
checks['source_code_files']=len(list((src/'code').rglob('*.py')))
checks['run_inputs']=len(list((src/'runs/20261111_lcat_cdrh3_multworkflow/inputs').iterdir()))
checks['benchmark_file_exists']=(bench/'benchmark_comparison.csv').exists()
checks['task_report_exists']=(res/'README.md').exists()
print(json.dumps(checks, indent=2))
if not all(v is True for k,v in checks.items() if isinstance(v,bool)): sys.exit(1)
