"""Check the bounded PR 227 publication; do not rerun scientific tools."""
import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


BASE = Path(__file__).resolve().parents[1]
audit = json.loads((BASE / 'artifact_naming_audit.json').read_text())
paths = [BASE / item['stored_repository_path'] for item in audit['mappings']]
assert len(paths) == len(set(paths)), 'duplicate mapped paths'
assert len(paths) == len({str(p).casefold() for p in paths}), 'case collision'
for item, path in zip(audit['mappings'], paths):
    assert path.is_file(), path
    assert item['original_repository_path'] == item['stored_repository_path']
    for component in path.relative_to(BASE).parts:
        assert not re.search(r'[<>:"/\\|?*\s]', component), path
        assert not component.endswith('.'), path
    if item['content_policy'] == 'preserve_scientific_bytes':
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item['baseline_sha256'], path
print(f'PASS: {len(paths)} filename mappings, safe paths and no case collisions')
print('PASS: scientific JSON/CSV bytes match pre-correction SHA-256 values')

scoped = set(paths)
scoped.update([BASE / 'README.md', BASE / 'tasks/README.md',
               BASE / 'benchmarks/README.md', BASE / 'results/README.md',
               BASE / 'ARTIFACT_NAMING.md', BASE / 'artifact_naming_audit.json',
               BASE / 'results/task-06-green-solvent-suzuki-optimization/validation_receipt.md'])
json_count = csv_count = links = 0
private_markers = re.compile(
    r'/home/|/Users/|X-Goog-Signature=|X-Amz-Signature=|'
    r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----|'
    r'gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{32,}'
)
for path in sorted(scoped):
    assert not private_markers.search(path.read_text()), path
    if path.suffix == '.json':
        json.loads(path.read_text())
        json_count += 1
    if path.suffix == '.csv':
        with path.open(newline='') as stream:
            rows = list(csv.reader(stream, strict=True))
        assert rows and len(rows[0]) == len(set(rows[0])), path
        assert all(len(row) == len(rows[0]) for row in rows[1:]), path
        csv_count += 1
    if path.suffix == '.md':
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            url = urlsplit(target)
            if url.scheme or not url.path:
                continue
            assert (path.parent / unquote(url.path)).exists(), (path, target)
            links += 1
print(f'PASS: {json_count} JSON files, {csv_count} CSV files, {links} local Markdown links')
print('PASS: scoped scan found no personal paths, signed-URL credentials or recognized token/key patterns')

for number in (4, 5, 6):
    directory = next((BASE / 'results').glob(f'task-{number:02d}-*'))
    record = json.loads((directory / 'task_record.json').read_text())
    assert record['task_id'] == directory.name
    for key in ('task_definition', 'benchmark_definition', 'paper_catalog', 'metrics'):
        assert (directory / record[key]).is_file(), (directory, key)
    for name in record['results']:
        assert (directory / name).is_file(), (directory, name)
    provenance = record['run_provenance']
    assert provenance['run_id'] is None
    assert provenance['unavailable_metadata']
    assert (directory / provenance['artifact_mapping']).resolve() == BASE / 'artifact_naming_audit.json'
    log = (directory / 'run_log.md').read_text()
    for job in provenance['service_jobs']:
        assert job['task_id'] == record['task_id']
        assert job['run_id'] is None
        assert job['doc_id'] in log
        assert job['model_identifier'] is None
    for section in ('tasks', 'benchmarks', 'results'):
        assert (BASE / section / directory.name / 'README.md').is_file()
print('PASS: Task 04–06 record links, folder parity and retained job IDs; missing run metadata explicit')

task = BASE / 'results/task-06-green-solvent-suzuki-optimization'
for section in ('benchmarks', 'results'):
    assert task.name in (BASE / section / 'README.md').read_text()
structures = json.loads((task / 'structure_validation.json').read_text())
assert len(structures) == 17 and all(row['valid'] for row in structures)
campaign = json.loads((task / 'optimizer_campaigns.json').read_text())
assert campaign['task_id'] == 'SC03'
assert campaign['real_outputs']['campaign_candidates_compiled'] == 480
with (task / 'condition_recommendations.csv').open(newline='') as stream:
    conditions = list(csv.DictReader(stream))
assert len(conditions) == campaign['real_outputs']['batch_size_returned'] == 12
assert len({row['condition_id'] for row in conditions}) == 12
assert sorted(int(row['batch_rank']) for row in conditions) == list(range(1, 13))
forward = json.loads((task / 'forward_predictions.json').read_text())
assert all(row['product'] == forward['top_product'] for row in conditions)
impurities = json.loads((task / 'impurity_candidates.json').read_text())
with (task / 'impurity_shifts.csv').open(newline='') as stream:
    assert all(row['tool_call_id'] == impurities['doc_id'] for row in csv.DictReader(stream))
print('PASS: Task 06 index entries and saved 17 structures, 480 candidates, 12 unique conditions, product/job consistency')
print('NOT RUN: scientific tools, structure recalculation, external links and experimental validation')
print('FILENAME EXCEPTION APPROVAL:', audit['approval']['status'])
print('Technical checks passed; filename approval is a separate maintainer decision.')
