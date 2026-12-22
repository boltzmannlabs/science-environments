"""Regression checks for record validation; no model calls or scientific execution."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from validate_run_records import (
    load_task_id_map,
    resolve_reference,
    validate_artifact_names,
    validate_benchmark_identity,
    validate_configuration_layout,
    validate_evaluation_record,
    validate_usage_accounting,
)

ENV = Path(__file__).resolve().parents[1]


class RecordValidationChecks(unittest.TestCase):
    def setUp(self):
        self.record = next((ENV / 'benchmark/evaluation').rglob('provenance.json'))
        self.metadata = json.loads(self.record.read_text())
        self.metadata['artifacts'] = [next(a for a in self.metadata['artifacts'] if a.get('filename_components'))]

    def test_existing_names(self):
        self.assertEqual(validate_artifact_names(self.record.parent, self.metadata), 1)

    def rejected(self, change):
        data = copy.deepcopy(self.metadata)
        change(data['artifacts'][0])
        with self.assertRaises((ValueError, KeyError)):
            validate_artifact_names(self.record.parent, data)

    def test_omitted_missing_field(self):
        self.rejected(lambda a: a['missing_source_fields'].pop())

    def test_false_missing_field(self):
        self.rejected(lambda a: a['missing_source_fields'].append('run_reference'))

    def test_duplicate_missing_field(self):
        self.rejected(lambda a: a['missing_source_fields'].append(a['missing_source_fields'][0]))

    def test_missing_declaration(self):
        self.rejected(lambda a: a.pop('missing_source_fields'))

    def test_component_and_declaration_disagree(self):
        self.rejected(lambda a: a['filename_components'].__setitem__('tool_name', 'claimed-tool'))

    def test_wrong_run(self):
        self.rejected(lambda a: a['filename_components'].__setitem__('run_reference', 'another-run'))

    def test_original_path_escape(self):
        self.rejected(lambda a: a.__setitem__('original_relative_path', '../../outside.csv'))

    def test_absolute_reference_rejected(self):
        with self.assertRaises(ValueError):
            resolve_reference(ENV / 'config', '/tmp/anything', ENV)

    def test_parent_reference_within_environment(self):
        self.assertEqual(resolve_reference(ENV / 'config', '../tasks/README.md', ENV), ENV / 'tasks/README.md')

    def test_reference_escape_rejected(self):
        with self.assertRaises(ValueError):
            resolve_reference(ENV / 'config', '../../../outside', ENV)

    def test_symlink_escape_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / 'env'
            root.mkdir()
            (root / 'escape').symlink_to(root.parent, target_is_directory=True)
            with self.assertRaises(ValueError):
                resolve_reference(root, 'escape/outside', root)

    def test_configuration_layout(self):
        self.assertEqual(validate_configuration_layout(ENV)['configurations_validated'], 19)

    def test_benchmark_assisted_scope_rejected(self):
        data = copy.deepcopy(self.metadata)
        data['approach'] = 'agent-with-specialist'
        with self.assertRaises(ValueError):
            validate_benchmark_identity(ENV, self.record, data)

    def test_benchmark_wrong_run_rejected(self):
        data = copy.deepcopy(self.metadata)
        data['run_id'] = 'another-run'
        with self.assertRaises(ValueError):
            validate_benchmark_identity(ENV, self.record, data)

    def test_usage_double_count_rejected(self):
        path = next((ENV / 'runs').glob('task_*/*/run.json'))
        run = json.loads(path.read_text())
        validate_usage_accounting(run)
        run['usage_accounting']['parent_plus_specialists']['token_total_excluding_reasoning_subset'] += 1
        with self.assertRaises(ValueError):
            validate_usage_accounting(run)

    def test_usage_overlap_rejected(self):
        path = next((ENV / 'runs').glob('task_*/*/run.json'))
        run = json.loads(path.read_text())
        run['usage_accounting']['specialist_session_ids'].append(run['native_session_ids'][0])
        with self.assertRaises(ValueError):
            validate_usage_accounting(run)

    def test_impossible_calendar_timestamp_rejected(self):
        data = copy.deepcopy(self.metadata)
        item = data['artifacts'][0]
        item['filename_components']['timestamp_utc'] = '20261399T259999Z'
        item['missing_source_fields'].remove('timestamp_utc')
        with self.assertRaises(ValueError):
            validate_artifact_names(self.record.parent, data)

    def test_parameter_reference_wrong_job_rejected(self):
        for record in (ENV / 'results').rglob('provenance.json'):
            data = json.loads(record.read_text())
            item = next((a for a in data['artifacts'] if a.get('filename_components', {}).get('parameters') == 'metadata'), None)
            if item:
                data['artifacts'] = [item]
                item['parameters_reference'] = item['parameters_reference'].split('#')[0] + '#entry-0'
                with self.assertRaises(ValueError):
                    validate_artifact_names(record.parent, data)
                return
        self.fail('Expected recorded native parameter fixture')

    def _run_eval_fixture(self, mutate_eval=None, drop_eval=False):
        task_map = load_task_id_map(ENV)
        run_path = ENV / 'runs/task_001_rml_stability/run_001_20261104_183716_b986fa/run.json'
        res_src = ENV / 'results/task_001_rml_stability/run_001_20261104_183716_b986fa'
        run = json.loads(run_path.read_text())
        prov = json.loads((res_src / 'provenance.json').read_text())
        ev = json.loads((res_src / 'evaluation.json').read_text())
        if mutate_eval:
            mutate_eval(ev)
        with tempfile.TemporaryDirectory() as tmp:
            res_tmp = Path(tmp) / 'task_001_rml_stability' / 'run_001_20261104_183716_b986fa'
            res_tmp.mkdir(parents=True)
            (res_tmp / 'evaluation_report.md').write_text('# Report\nValid repo-linked report.\n', encoding='utf-8')
            if not drop_eval:
                (res_tmp / 'evaluation.json').write_text(json.dumps(ev, indent=2), encoding='utf-8')
            validate_evaluation_record(ENV, res_tmp, run, prov, task_map)

    def test_evaluation_record_valid(self):
        self._run_eval_fixture()

    def test_evaluation_null_classification_and_regression_allowed(self):
        self._run_eval_fixture(lambda e: e['outcome'].__setitem__('classification', None))
        self._run_eval_fixture(lambda e: e['outcome'].__setitem__('regression', None))
        self._run_eval_fixture(lambda e: e['outcome'].update({'classification': None, 'regression': None}))

    def test_evaluation_boolean_scores_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e['outcome'].__setitem__('classification', True))
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e['outcome'].__setitem__('regression', False))

    def test_evaluation_stage_subscore_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e['outcome'].__setitem__('sub_score', 5.0))

    def test_evaluation_missing_file_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(drop_eval=True)

    def test_evaluation_descriptive_task_id_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e.__setitem__('task_id', 'task_001_rml_stability'))

    def test_evaluation_mismatched_task_id_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e.__setitem__('task_id', 'TASK-002'))

    def test_evaluation_short_run_id_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e.__setitem__('run_id', '20261104_183716_b986fa'))

    def test_evaluation_invalid_classification_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e['outcome'].__setitem__('classification', 2))

    def test_evaluation_out_of_range_regression_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e['outcome'].__setitem__('regression', 10.5))

    def test_evaluation_missing_stage_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e.pop('outcome'))

    def test_evaluation_extra_property_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e.__setitem__('fev_label', 'pass'))

    def test_evaluation_invalid_status_rejected(self):
        with self.assertRaises(ValueError):
            self._run_eval_fixture(lambda e: e.__setitem__('evaluation_status', 'unknown_status'))


if __name__ == '__main__':
    unittest.main()
