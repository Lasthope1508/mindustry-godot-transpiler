import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseSaveProof.gd'

PROOF_KEYS = ['puts_order', 'utimei_key', 'turn_key', 'values_echo', 'negative_values', 'zero_values', 'puts_count', 'value_types_int']
EXPECTED_EXPRS = ['    private void save(){', '        Core.settings.put("utimei", seconds);', '        Core.settings.put("turn", turn);']
SYMBOLS = ['source_universe_save_state_input.seconds', 'source_universe_save_state_input.turn', 'source_universe_save_state_result.settings_puts']


class C08UniverseSaveTests(unittest.TestCase):
    def test_c08_universe_save_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.save()', ledger['N2742']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2742']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_save_state', ledger['N2742']['godot_owner'])
        self.assertIn('/root/C08UniverseSaveProof', ledger['N2742']['runtime_proof'])
        for name in ['test_c08_universe_save_registration', 'test_all_c08_universe_save_input_evidence_is_exact', 'test_universe_save_state', 'test_reference_graph_and_actual_c08_universe_save']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2742']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUniverseState.source_universe_save_state'))
        self.assertTrue(ledger['N2742']['deferred_exprs'])

    def test_all_c08_universe_save_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_save_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2742']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_save_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_universe_save_state(', state)
        self.assertLess(state.index('static func source_universe_secondsf_state('), state.index('static func source_universe_save_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_save(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseSaveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_SAVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
