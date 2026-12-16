import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlLoadAsyncProof.gd'

PROOF_KEYS = ['la_scl_reciprocal', 'la_scl_fraction', 'la_set_catch_back', 'la_defaults_exact', 'la_defaults_order', 'la_saves_load_last', 'la_ops_order', 'la_rgba_passthrough']

EXPECTED_EXPRS = ['    public void loadAsync(){', '        Draw.scl = 1f / Core.atlas.find("scale_marker").width;', '        Core.input.setCatch(KeyCode.back, true);', '        Core.settings.defaults(', '        "ip", "localhost",', '        "color-0", playerColors[8].rgba(),', '        "name", "",', '        "lastBuild", 0', '        saves.load();']

INPUT_SYMBOLS = ['source_control_load_async_state_input.scale_marker_width', 'source_control_load_async_state_input.player_color_rgba', 'source_control_load_async_state_result.ops', 'source_control_load_async_state_result.draw_scl', 'source_control_load_async_state_result.defaults']


class ControlLoadAsyncTests(unittest.TestCase):
    def test_c08_control_load_async_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.loadAsync()', ledger['N2813']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2813']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_load_async_state', ledger['N2813']['godot_owner'])
        self.assertIn('/root/C08ControlLoadAsyncProof', ledger['N2813']['runtime_proof'])
        for name in ['test_c08_control_load_async_registration', 'test_all_c08_control_load_async_input_evidence_is_exact', 'test_control_load_async_state', 'test_reference_graph_and_actual_c08_control_load_async']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2813']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_load_async_state'))
        self.assertTrue(ledger['N2813']['deferred_exprs'])

    def test_all_c08_control_load_async_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_load_async_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2813']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_load_async_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_place_land_build_state('), state_text.index('static func source_control_load_async_state('))
        self.assertLess(state_text.index('static func source_control_load_async_state('), state_text.index('static func source_control_load_sync_state('))
        self.assertIn('static func source_control_load_async_state(scale_marker_width: float, player_color_rgba: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_load_async(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlLoadAsyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_LOAD_ASYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
