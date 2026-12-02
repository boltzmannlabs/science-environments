"""Inventory retained run code without importing or executing scientific scripts."""
from pathlib import Path
import ast
import csv
import hashlib
import json
import warnings

LANGUAGES={'.py':'python','.sh':'shell','.bash':'shell','.r':'r','.jl':'julia',
           '.ipynb':'notebook','.js':'javascript','.ts':'typescript','.sql':'sql',
           '.c':'c','.cpp':'cpp','.h':'header','.m':'matlab'}

def describe_code(file):
    """Return observed source metadata; syntax parsing is not execution validation."""
    raw=file.read_bytes();text=raw.decode('utf-8',errors='replace')
    record={'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),
            'language':LANGUAGES[file.suffix.lower()],'python_parse_status':'not_applicable',
            'functions':'','classes':'','purpose':'','python_diagnostics':''}
    if file.suffix.lower()=='.py':
        try:
            with warnings.catch_warnings(record=True) as captured:
                warnings.simplefilter('always',SyntaxWarning)
                tree=ast.parse(text,filename=str(file))
            record['python_parse_status']='parsed_with_warnings' if captured else 'parsed'
            record['python_diagnostics']='; '.join(str(w.message) for w in captured)
            record['functions']=';'.join(n.name for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)))
            record['classes']=';'.join(n.name for n in tree.body if isinstance(n,ast.ClassDef))
            doc=ast.get_docstring(tree)
            record['purpose']=doc.splitlines()[0][:240] if doc else ''
        except (SyntaxError,ValueError,RecursionError) as error:
            record['python_parse_status']='not_parsed_archived_as_found'
            record['python_diagnostics']=str(error)
    return record

def build_catalog(environment):
    """Catalogue genuine run-specific code while keeping reusable source separate."""
    environment=Path(environment);rows=[]
    records=[(file,json.loads(file.read_text())) for file in sorted((environment/'runs').glob('task_*/*/run.json'))]
    chat_names={metadata['native_session_id']:metadata['chat_name'] for _,metadata in records
                if metadata.get('native_session_id') and metadata.get('chat_name')}
    for file,metadata in records:
        root=file.parent
        lineage=metadata.get('lineage')
        native=metadata.get('native_session_id')
        if native is None and isinstance(lineage,dict):native=lineage.get('native_session_id')
        for file in sorted((root/'code').rglob('*')):
            if file.is_file() and file.suffix.lower() in LANGUAGES:
                rows.append({'task_id':metadata['task_id'],'run_id':metadata['run_id'],
                    'record_kind':metadata.get('record_kind','scientific_execution_archive'),
                    'chat_name':chat_names.get(native,''),'native_session_id':native or '',
                    'path':str(file.relative_to(environment)),**describe_code(file),
                    'validation_scope':'Source exists and checksum verified; no scientific script imported or executed.'})
    return rows

def write_catalog(environment):
    """Write the source inventory without changing structural README guides."""
    environment=Path(environment);rows=build_catalog(environment);out=environment/'src/CODE_CATALOG.csv'
    fields=list(rows[0]) if rows else ['task_id','run_id','path','sha256']
    with out.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader();writer.writerows(rows)
    return len(rows)
