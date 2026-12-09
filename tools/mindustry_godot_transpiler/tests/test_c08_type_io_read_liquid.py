import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadLiquidProof.gd'

PROOF_KEYS = ['liquid_minus_one_is_null', 'liquid_value_is_name', 'liquid_is_variant', 'liquid_returns_one_key_envelope', 'liquid_result_has_liquid_key', 'liquid_deterministic', 'liquid_stateless_across_calls', 'liquid_zero_is_name']

EXPECTED_EXPRS = ['    public static Liquid readLiquid(Reads read){', '        short id = read.s();', '        return id == -1 ? null : content.liquid(id);', 'public class TypeIO{']


class C08TypeIoReadLiquidTests(unittest.TestCase):
    def test_c08_type_io_read_liquid_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readLiquid(Reads) (TypeIO.java:1087-1090) is one
        # of the four bundled TypeIO content-ID lookups
        # of N2650 (batch C8-34 SLOT-A1, Tier A).
        # Frame: the GD function receives the values
        # the Java Reads stream would have produced,
        # already read -- there is no stream in GD.
        self.assertIn(
            'TypeIO.readLiquid(Reads)',
            ledger['N2650']['java_method'],
        )
        for symbol_name in ['source_type_io_read_liquid_state_input.id', 'source_type_io_read_liquid_state_input.liquid_name', 'source_type_io_read_liquid_state_result.liquid']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2650']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_liquid_state',
            ledger['N2650']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadLiquidProof',
            ledger['N2650']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_liquid_registration', 'test_all_c08_type_io_read_liquid_input_evidence_is_exact', 'test_type_io_read_liquid_state', 'test_reference_graph_and_actual_c08_type_io_read_liquid']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2650']['tests'])
        for symbol_name in ['source_type_io_read_liquid_state_input.id', 'source_type_io_read_liquid_state_input.liquid_name', 'source_type_io_read_liquid_state_result.liquid']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_liquid_state'))
        self.assertTrue(ledger['N2650']['deferred_exprs'])

    def test_all_c08_type_io_read_liquid_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_liquid_state_input.id', 'source_type_io_read_liquid_state_input.liquid_name', 'source_type_io_read_liquid_state_result.liquid']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_liquid_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2650']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_liquid_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readLiquid(Reads) (TypeIO.java:1087-1090):
        # the GD function follows the frame of the
        # C8-30 SLOT-A1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (417 -> 1221).
        self.assertIn('static func source_type_io_read_liquid_state(id: int, liquid_name: Variant) -> Dictionary:', type_io_state)
        self.assertIn('return {"liquid": null if id == -1 else liquid_name}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_content_state'), type_io_state.index('static func source_type_io_read_liquid_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_liquid_state'), type_io_state.index('static func source_type_io_read_bullet_type_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_liquid(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadLiquidProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_LIQUID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
