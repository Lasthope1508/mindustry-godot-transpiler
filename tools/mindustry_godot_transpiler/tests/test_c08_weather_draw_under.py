import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherDrawUnderProof.gd'

PROOF_KEYS = ['null_state_noop', 'token_state_noop', 'ops_always_empty', 'never_throws', 'deterministic_repeat', 'asymmetric_with_override', 'empty_body_no_side_effects', 'result_shape']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_weather_draw_under_state_input.state', 'source_weather_draw_under_state_result.ops', 'source_weather_draw_under_state_result.thrown_error', 'source_weather_draw_under_state_result.thrown_stage']


class C08WeatherDrawUnderTests(unittest.TestCase):
    def test_c08_weather_draw_under_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.drawUnder(WeatherState)', ledger['N2962']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2962']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_draw_under_state', ledger['N2962']['godot_owner'])
        self.assertIn('/root/C08WeatherDrawUnderProof', ledger['N2962']['runtime_proof'])
        for name in ['test_c08_weather_draw_under_registration', 'test_all_c08_weather_draw_under_input_evidence_is_exact', 'test_weather_draw_under_state', 'test_reference_graph_and_actual_c08_weather_draw_under']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2962']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_under_state'))
        self.assertTrue(ledger['N2962']['deferred_exprs'])
        self.assertTrue(any('owned shared' in d.lower() for d in ledger['N2962']['deferred_exprs']))

    def test_all_c08_weather_draw_under_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_draw_under_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2962']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_draw_under_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_draw_under_state(', state)
        self.assertLess(state.index('static func source_weather_draw_over_state('), state.index('static func source_weather_draw_under_state('))
        self.assertLess(state.index('static func source_weather_draw_under_state('), state.index('static func source_weather_draw_particles_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_draw_under(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherDrawUnderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_DRAW_UNDER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
