import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadItemProof.gd'

PROOF_KEYS = ['item_minus_one_is_null', 'item_value_is_name', 'item_is_variant', 'item_returns_one_key_envelope', 'item_result_has_item_key', 'item_deterministic', 'item_stateless_across_calls', 'item_zero_is_name']

EXPECTED_EXPRS = ['    public static Item readItem(Reads read){', '        short id = read.s();', '        return id == -1 ? null : content.item(id);', 'public class TypeIO{']


class C08TypeIoReadItemTests(unittest.TestCase):
    def test_c08_type_io_read_item_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readItem(Reads) (TypeIO.java:1104-1107) is one
        # of the four bundled TypeIO content-ID lookups
        # of N2650 (batch C8-34 SLOT-A1, Tier A).
        # Frame: the GD function receives the values
        # the Java Reads stream would have produced,
        # already read -- there is no stream in GD.
        # NOT the plural readItems(Reads) ported by
        # N2611: the jm check uses the `(` terminator
        # and the normalized form, so the plural is
        # a different method.
        self.assertIn(
            'TypeIO.readItem(Reads)',
            ledger['N2650']['java_method'],
        )
        for symbol_name in ['source_type_io_read_item_state_input.id', 'source_type_io_read_item_state_input.item_name', 'source_type_io_read_item_state_result.item']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2650']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_item_state',
            ledger['N2650']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadItemProof',
            ledger['N2650']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_item_registration', 'test_all_c08_type_io_read_item_input_evidence_is_exact', 'test_type_io_read_item_state', 'test_reference_graph_and_actual_c08_type_io_read_item']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2650']['tests'])
        for symbol_name in ['source_type_io_read_item_state_input.id', 'source_type_io_read_item_state_input.item_name', 'source_type_io_read_item_state_result.item']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_item_state'))
        self.assertTrue(ledger['N2650']['deferred_exprs'])

    def test_all_c08_type_io_read_item_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_item_state_input.id', 'source_type_io_read_item_state_input.item_name', 'source_type_io_read_item_state_result.item']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_item_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2650']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_item_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readItem(Reads) (TypeIO.java:1104-1107):
        # the GD function follows the frame of the
        # C8-30 SLOT-A1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (417 -> 1221).
        self.assertIn('static func source_type_io_read_item_state(id: int, item_name: Variant) -> Dictionary:', type_io_state)
        self.assertIn('return {"item": null if id == -1 else item_name}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_bullet_type_state'), type_io_state.index('static func source_type_io_read_item_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_item_state'), type_io_state.index('static func source_type_io_read_sound_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_item(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadItemProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_ITEM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
