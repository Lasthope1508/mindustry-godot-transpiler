import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererSetupBloomProof.gd'

PROOF_KEYS = ['sb_no_bloom_creates', 'sb_existing_disposed_then_created', 'sb_create_error_caught', 'sb_create_error_bloom_stays_null', 'sb_dispose_error_skips_create', 'sb_dispose_error_keeps_old_bloom', 'sb_error_disables_setting', 'sb_success_keeps_setting']

EXPECTED_EXPRS = ['    void setupBloom(){', '            bloom = new Bloom(true);', '            settings.put("bloom", false);', '            ui.showErrorMessage("@error.bloom");']

INPUT_SYMBOLS = ['source_renderer_setup_bloom_state_input.state', 'source_renderer_setup_bloom_state_input.dispose_error', 'source_renderer_setup_bloom_state_input.bloom_error', 'source_renderer_setup_bloom_state_input.new_bloom', 'source_renderer_setup_bloom_state_result.ops', 'source_renderer_setup_bloom_state_result.state']


class RendererSetupBloomTests(unittest.TestCase):
    def test_c08_renderer_setup_bloom_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.setupBloom()', ledger['N2815']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2815']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_setup_bloom_state', ledger['N2815']['godot_owner'])
        self.assertIn('/root/C08RendererSetupBloomProof', ledger['N2815']['runtime_proof'])
        for name in ['test_c08_renderer_setup_bloom_registration', 'test_all_c08_renderer_setup_bloom_input_evidence_is_exact', 'test_renderer_setup_bloom_state', 'test_reference_graph_and_actual_c08_renderer_setup_bloom']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2815']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_setup_bloom_state'))
        self.assertTrue(ledger['N2815']['deferred_exprs'])

    def test_all_c08_renderer_setup_bloom_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_setup_bloom_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2815']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_setup_bloom_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_renderer_resume_state('), state_text.index('static func source_renderer_setup_bloom_state('))
        self.assertLess(state_text.index('static func source_renderer_setup_bloom_state('), state_text.index('static func source_renderer_toggle_bloom_state('))
        self.assertIn('static func source_renderer_setup_bloom_state(state: Dictionary, dispose_error: Variant, bloom_error: Variant, new_bloom: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_setup_bloom(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererSetupBloomProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_SETUP_BLOOM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
