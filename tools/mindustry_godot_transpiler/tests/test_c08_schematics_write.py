import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsWriteProof.gd'

PROOF_KEYS = ['schematics_write_ops', 'schematics_write_identity', 'schematics_write_buffer_args', 'schematics_write_no_throw', 'schematics_write_throws_skips_delegate', 'schematics_write_keys', 'schematics_write_repeatable', 'schematics_write_not_empty']

EXPECTED_EXPRS = ['    public static void write(Schematic schematic, Fi file) throws IOException{', '        write(schematic, file.write(false, 1024));']

INPUT_SYMBOLS = ['source_schematics_write_state_input.schematic', 'source_schematics_write_state_input.file', 'source_schematics_write_state_input.write_throws', 'source_schematics_write_state_result.ops', 'source_schematics_write_state_result.throws']


class C08SchematicsWriteTests(unittest.TestCase):
    def test_c08_schematics_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.write(Schematic, Fi)', ledger['N2776']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2776']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_write_state', ledger['N2776']['godot_owner'])
        self.assertIn('/root/C08SchematicsWriteProof', ledger['N2776']['runtime_proof'])
        for name in ['test_c08_schematics_write_registration', 'test_all_c08_schematics_write_input_evidence_is_exact', 'test_schematics_write_state', 'test_reference_graph_and_actual_c08_schematics_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2776']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_write_state'))
        self.assertTrue(ledger['N2776']['deferred_exprs'])

    def test_all_c08_schematics_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2776']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_write_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_write_state(schematic: Variant, file: Variant, write_throws: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_write_state("),
            state.index("static func source_schematics_map_config_state("),
        )
        self.assertLess(
            state.index("static func source_schematics_read_base64_state("),
            state.index("static func source_schematics_write_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
