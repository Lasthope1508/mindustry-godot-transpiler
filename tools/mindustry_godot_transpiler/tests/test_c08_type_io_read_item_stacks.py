import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadItemStacksProof.gd'

PROOF_KEYS = ['item_stacks_value_is_array', 'item_stacks_empty_is_empty', 'item_stacks_is_array', 'item_stacks_returns_one_key_envelope', 'item_stacks_result_has_stacks_key', 'item_stacks_deterministic', 'item_stacks_stateless_across_calls', 'item_stacks_entries_are_dicts']

EXPECTED_EXPRS = ['    public static ItemStack[] readItemStacks(Reads read){', '        short count = read.s();', '            stacks[i] = readItems(read);', '        return stacks;', 'public class TypeIO{']


class C08TypeIoReadItemStacksTests(unittest.TestCase):
    def test_c08_type_io_read_item_stacks_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readItemStacks(Reads) (TypeIO.java:986-992)
        # is one of the six bundled TypeIO composite
        # decodes of N2653 (batch C8-35 SLOT-B2, Tier B).
        # Frame: the GD function receives the already-read
        # short count and the fully decoded ItemStack
        # array the nested readItems calls would have
        # produced, already read -- there is no stream in
        # GD. Each entry is a readItems(Reads) result
        # dict {"item", "amount"} (N2611).
        self.assertIn(
            'TypeIO.readItemStacks(Reads)',
            ledger['N2653']['java_method'],
        )
        for symbol_name in ['source_type_io_read_item_stacks_state_input.count', 'source_type_io_read_item_stacks_state_input.stacks', 'source_type_io_read_item_stacks_state_result.stacks']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2653']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_item_stacks_state',
            ledger['N2653']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadItemStacksProof',
            ledger['N2653']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_item_stacks_registration', 'test_all_c08_type_io_read_item_stacks_input_evidence_is_exact', 'test_type_io_read_item_stacks_state', 'test_reference_graph_and_actual_c08_type_io_read_item_stacks']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2653']['tests'])
        for symbol_name in ['source_type_io_read_item_stacks_state_input.count', 'source_type_io_read_item_stacks_state_input.stacks', 'source_type_io_read_item_stacks_state_result.stacks']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_item_stacks_state'))
        self.assertTrue(ledger['N2653']['deferred_exprs'])

    def test_all_c08_type_io_read_item_stacks_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_item_stacks_state_input.count', 'source_type_io_read_item_stacks_state_input.stacks', 'source_type_io_read_item_stacks_state_result.stacks']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_item_stacks_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2653']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_item_stacks_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readItemStacks(Reads) (TypeIO.java:986-992):
        # the GD function follows the frame of the
        # C8-30 SLOT-B2 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (975 readItems -> 986
        # readItemStacks -> 1002 readLiquidStacks).
        self.assertIn('static func source_type_io_read_item_stacks_state(count: int, stacks: Array) -> Dictionary:', type_io_state)
        self.assertIn('return {"stacks": stacks}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_items_state'), type_io_state.index('static func source_type_io_read_item_stacks_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_item_stacks_state'), type_io_state.index('static func source_type_io_read_liquid_stacks_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_item_stacks(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadItemStacksProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_ITEM_STACKS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
