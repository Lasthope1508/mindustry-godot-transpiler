import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererResumeProof.gd'

PROOF_KEYS = ['renderer_resume_both_true_resumes', 'renderer_resume_setting_false_short_circuit', 'renderer_resume_bloom_absent_no_resume', 'renderer_resume_guard_two_when_setting_true', 'renderer_resume_op_shape', 'renderer_resume_no_ops_when_blocked', 'renderer_resume_resumed_flag', 'renderer_resume_both_false_evaluated_one']

EXPECTED_EXPRS = ['    public void resume(){', '        if(settings.getBool("bloom") && bloom != null){', '            bloom.resume();']

INPUT_SYMBOLS = ['source_renderer_resume_state_input.bloom_setting', 'source_renderer_resume_state_input.bloom_present', 'source_renderer_resume_state_result.ops', 'source_renderer_resume_state_result.resumed', 'source_renderer_resume_state_result.guard_evaluated']


class C08RendererResumeTests(unittest.TestCase):
    def test_c08_renderer_resume_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.resume()', ledger['N2765']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2765']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_resume_state', ledger['N2765']['godot_owner'])
        self.assertIn('/root/C08RendererResumeProof', ledger['N2765']['runtime_proof'])
        for name in ['test_c08_renderer_resume_registration', 'test_all_c08_renderer_resume_input_evidence_is_exact', 'test_renderer_resume_state', 'test_reference_graph_and_actual_c08_renderer_resume']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2765']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_resume_state'))
        self.assertTrue(ledger['N2765']['deferred_exprs'])

    def test_all_c08_renderer_resume_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_resume_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2765']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_resume_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_resume_state(bloom_setting: bool, bloom_present: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_renderer_dispose_state("),
            state.index("static func source_renderer_resume_state("),
        )
        self.assertLess(
            state.index("static func source_renderer_resume_state("),
            state.index("static func source_renderer_toggle_bloom_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_resume(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererResumeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_RESUME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
