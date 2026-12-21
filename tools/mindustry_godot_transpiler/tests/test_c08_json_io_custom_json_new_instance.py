import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceJsonIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08JsonIOCustomJsonNewInstanceProof.gd'

PROOF_KEYS = ['null_base_super', 'null_base_no_class_check', 'mismatch_super', 'mismatch_class_checked', 'match_returns_base', 'match_no_super_ops', 'completed', 'base_identity']

EXPECTED_EXPRS = ['        protected Object newInstance(Class type){', '            if(baseObject == null || baseObject.getClass() != type){', '                return super.newInstance(type);', '            return baseObject;']

INPUT_SYMBOLS = ['source_json_io_custom_json_new_instance_state_input.base_present', 'source_json_io_custom_json_new_instance_state_input.base_class', 'source_json_io_custom_json_new_instance_state_input.type', 'source_json_io_custom_json_new_instance_state_input.base_object', 'source_json_io_custom_json_new_instance_state_input.super_result', 'source_json_io_custom_json_new_instance_state_result.ops', 'source_json_io_custom_json_new_instance_state_result.result', 'source_json_io_custom_json_new_instance_state_result.base_class_evaluated', 'source_json_io_custom_json_new_instance_state_result.completed']


class C08JsonIoCustomJsonNewInstanceTests(unittest.TestCase):
    def test_c08_json_io_custom_json_new_instance_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('JsonIO.CustomJson.newInstance(Class)', ledger['N2868']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2868']['source_symbols'])
        self.assertIn('SourceJsonIOState.source_json_io_custom_json_new_instance_state', ledger['N2868']['godot_owner'])
        self.assertIn('/root/C08JsonIOCustomJsonNewInstanceProof', ledger['N2868']['runtime_proof'])
        for name in ['test_c08_json_io_custom_json_new_instance_registration', 'test_all_c08_json_io_custom_json_new_instance_input_evidence_is_exact', 'test_json_io_custom_json_new_instance_state', 'test_reference_graph_and_actual_c08_json_io_custom_json_new_instance']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2868']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceJsonIOState.source_json_io_custom_json_new_instance_state'))
        self.assertTrue(ledger['N2868']['deferred_exprs'])

    def test_all_c08_json_io_custom_json_new_instance_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceJsonIOState.source_json_io_custom_json_new_instance_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/JsonIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2868']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_json_io_custom_json_new_instance_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_json_io_custom_json_from_base_json_state('), state_text.index('static func source_json_io_custom_json_new_instance_state('))
        self.assertIn('static func source_json_io_custom_json_new_instance_state(base_present: bool, base_class: Variant, type: Variant, base_object: Variant, super_result: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_json_io_custom_json_new_instance(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08JsonIOCustomJsonNewInstanceProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_JSON_IO_CUSTOM_JSON_NEW_INSTANCE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
