import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PATCHER_STATE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherCopyArrayProof.gd'

PROOF_KEYS = ['copy_array_int_clone_independent', 'copy_array_object_clone_independent', 'copy_array_empty_unchanged', 'copy_array_preserves_values', 'copy_array_bool_kind', 'copy_array_double_kind', 'copy_array_returns_one_key_envelope', 'copy_array_deterministic']

EXPECTED_EXPRS = ['    static Object copyArray(Object object){', '        if(object instanceof int[] i) return i.clone();', '        else if(object instanceof long[] i) return i.clone();', '        else if(object instanceof short[] i) return i.clone();', '        else if(object instanceof byte[] i) return i.clone();', '        else if(object instanceof boolean[] i) return i.clone();', '        else if(object instanceof char[] i) return i.clone();', '        else if(object instanceof float[] i) return i.clone();', '        else if(object instanceof double[] i) return i.clone();', '        else return ((Object[])object).clone();', 'public class DataPatcher{']


class C08DataPatcherCopyArrayTests(unittest.TestCase):
    def test_c08_data_patcher_copy_array_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # DataPatcher.copyArray(Object)
        # (DataPatcher.java:815-825) is one of the
        # five bundled schematics/mod methods of
        # N2659 (batch C8-36 SLOT-B8, Tier B,
        # canonical-only). Type-switch array clone
        # (returns a new array/dict).
        self.assertIn(
            'DataPatcher.copyArray(Object)',
            ledger['N2659']['java_method'],
        )
        for symbol_name in ['source_data_patcher_copy_array_state_input.kind', 'source_data_patcher_copy_array_state_input.values', 'source_data_patcher_copy_array_state_result.array']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2659']['source_symbols'],
                )
        self.assertIn(
            'SourceDataPatcherState.source_data_patcher_copy_array_state',
            ledger['N2659']['godot_owner'],
        )
        self.assertIn(
            '/root/C08DataPatcherCopyArrayProof',
            ledger['N2659']['runtime_proof'],
        )
        for name in ['test_c08_data_patcher_copy_array_registration', 'test_all_c08_data_patcher_copy_array_input_evidence_is_exact', 'test_data_patcher_copy_array_state', 'test_reference_graph_and_actual_c08_data_patcher_copy_array']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2659']['tests'])
        for symbol_name in ['source_data_patcher_copy_array_state_input.kind', 'source_data_patcher_copy_array_state_input.values', 'source_data_patcher_copy_array_state_result.array']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_copy_array_state'))
        self.assertTrue(ledger['N2659']['deferred_exprs'])

    def test_all_c08_data_patcher_copy_array_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_data_patcher_copy_array_state_input.kind', 'source_data_patcher_copy_array_state_input.values', 'source_data_patcher_copy_array_state_result.array']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_copy_array_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2659']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_copy_array_state(self):
        patcher_state = PATCHER_STATE.read_text(encoding='utf-8')
        # DataPatcher.copyArray(Object)
        # (DataPatcher.java:815-825): the nine
        # instanceof branches all clone; GD
        # duplicates the precomputed values array.
        # After checkField (Java 745), before
        # FieldData.toString (Java 841) in Java
        # order.
        for line in ['static func source_data_patcher_copy_array_state(kind: String, values: Array) -> Dictionary:', 'return {"array": values.duplicate()}']:
            with self.subTest(line=line):
                self.assertIn(line, patcher_state)
        # Placement: checkField < copyArray < FieldData.toString.
        self.assertLess(
            patcher_state.index('static func source_data_patcher_check_field_state('),
            patcher_state.index('static func source_data_patcher_copy_array_state('),
        )
        self.assertLess(
            patcher_state.index('static func source_data_patcher_copy_array_state('),
            patcher_state.index('static func source_field_data_to_string_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_copy_array(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherCopyArrayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_COPY_ARRAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
