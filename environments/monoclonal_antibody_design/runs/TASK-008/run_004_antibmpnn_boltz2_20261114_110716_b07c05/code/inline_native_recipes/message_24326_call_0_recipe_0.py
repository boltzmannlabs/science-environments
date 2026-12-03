import json, re
TASK='task_008_egfr_scfv_design'
for run in ('run_001','run_002','run_003'):
    d=json.load(open(f'results/{TASK}/{run}/run.json'))
    hits=[]
    def walk(v,path=''):
        if isinstance(v,dict):
            for k,c in v.items(): walk(c,path+'/'+k)
        elif isinstance(v,list):
            for i,c in enumerate(v): walk(c,f'{path}[{i}]')
        elif isinstance(v,str) and v.startswith('@'):
            # an alias must be EXACTLY a path; anything after whitespace/paren is prose contamination
            clean=re.match(r'^@(src|results)/[^\s()]+$',v)
            if not clean: hits.append((path,v))
    walk(d)
    print(run,'prose-contaminated aliases:',hits or 'NONE')
    # also show run_003 eval_set context
    if run=='run_003':
        s=json.dumps(d,indent=1)
        for m in re.finditer(r'.*eval_set.*',s): print('  ctx:',m.group(0).strip()[:150])
