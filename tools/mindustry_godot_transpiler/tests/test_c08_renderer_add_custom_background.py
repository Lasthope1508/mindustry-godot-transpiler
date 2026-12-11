import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererAddCustomBackgroundProof.gd'

PROOF_KEYS = ['registered', 'token_identity', 'input_kept', 'overwrite_same_name', 'other_entry_kept', 'null_render_stored', 'two_keys', 'name_returned']

EXPECTED_EXPRS = ['public class Renderer implements ApplicationListener{', '    public void addCustomBackground(String name, Runnable render){', '        customBackgrounds.put(name, render);']

INPUT_SYMBOLS = ['source_renderer_add_custom_background_input.custom_backgrounds', 'source_renderer_add_custom_background_input.name', 'source_renderer_add_custom_background_input.render', 'source_renderer_add_custom_background_result.custom_backgrounds', 'source_renderer_add_custom_background_result.name']


class C08RendererAddCustomBackgroundTests(unittest.TestCase):
    def test_c08_renderer_add_custom_background_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.addCustomBackground(String, Runnable)', ledger['N2700']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2700']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_add_custom_background_state', ledger['N2700']['godot_owner'])
        self.assertIn('/root/C08RendererAddCustomBackgroundProof', ledger['N2700']['runtime_proof'])
        for name in ['test_c08_renderer_add_custom_background_registration', 'test_all_c08_renderer_add_custom_background_input_evidence_is_exact', 'test_renderer_add_custom_background_state', 'test_reference_graph_and_actual_c08_renderer_add_custom_background']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2700']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_add_custom_background_state'))
        self.assertTrue(ledger['N2700']['deferred_exprs'])

    def test_all_c08_renderer_add_custom_background_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_add_custom_background_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2700']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_add_custom_background_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_renderer_add_custom_background_state(custom_backgrounds: Dictionary, name: String, render: Variant) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_renderer_add_env_renderer_state('), state_text.index('static func source_renderer_add_custom_background_state('))
        self.assertLess(state_text.index('static func source_renderer_add_custom_background_state('), state_text.index('static func source_renderer_is_cutscene_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_add_custom_background(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererAddCustomBackgroundProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_ADD_CUSTOM_BACKGROUND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
