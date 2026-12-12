import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicStileSetProof.gd'

PROOF_KEYS = ['block_from_other', 'xy_from_other', 'config_from_other', 'rotation_from_other', 'null_config_from_other', 'negative_xy_from_other', 'extra_target_keys_preserved', 'input_not_mutated']

EXPECTED_EXPRS = ['    public static class Stile{', '        public Stile set(Stile other){', '            block = other.block;', '            x = other.x;', '            y = other.y;', '            config = other.config;', '            rotation = other.rotation;']

INPUT_SYMBOLS = ['source_schematic_stile_set_input.stile', 'source_schematic_stile_set_input.other', 'source_schematic_stile_set_result.stile']


class C08SchematicStileSetTests(unittest.TestCase):
    def test_c08_schematic_stile_set_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematic.Stile.set(Stile)', ledger['N2720']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2720']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematic_stile_set_state', ledger['N2720']['godot_owner'])
        self.assertIn('/root/C08SchematicStileSetProof', ledger['N2720']['runtime_proof'])
        for name in ['test_c08_schematic_stile_set_registration', 'test_all_c08_schematic_stile_set_input_evidence_is_exact', 'test_schematic_stile_set_state', 'test_reference_graph_and_actual_c08_schematic_stile_set']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2720']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_stile_set_state'))
        self.assertTrue(ledger['N2720']['deferred_exprs'])

    def test_all_c08_schematic_stile_set_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_stile_set_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2720']['exact_exprs'], expr)

    def test_schematic_stile_set_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_schematic_compare_to_state('), state_text.index('static func source_schematic_stile_set_state('))
        self.assertLess(state_text.index('static func source_schematic_stile_set_state('), state_text.index('static func source_schematic_stile_copy_state('))
        self.assertIn('static func source_schematic_stile_set_state(stile: Dictionary, other: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_stile_set(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicStileSetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_STILE_SET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
