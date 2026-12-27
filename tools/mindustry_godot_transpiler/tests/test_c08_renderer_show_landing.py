import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererShowLandingProof.gd'

PROOF_KEYS = ['happy_path_assigns_all', 'null_land_core_npe_after_assign', 'duration_throw_keeps_land_time', 'begin_launch_throw_keeps_camerascale', 'zoom_throw_after_begin_launch', 'begin_launch_false_no_hides', 'land_time_in_relation', 'float32_fields']

EXPECTED_EXPRS = ['    public void showLanding(LaunchAnimator landCore){', '        this.launchAnimator = landCore;', '        launching = false;', '        landTime = landCore.launchDuration();', '        landCore.beginLaunch(false);', '        camerascale = landCore.zoomLaunch();']

INPUT_SYMBOLS = ['source_renderer_show_landing_state_input.land_core', 'source_renderer_show_landing_state_input.launch_duration', 'source_renderer_show_landing_state_input.launch_duration_throws', 'source_renderer_show_landing_state_input.begin_launch_throws', 'source_renderer_show_landing_state_input.zoom_launch', 'source_renderer_show_landing_state_input.zoom_launch_throws', 'source_renderer_show_landing_state_input.previous_launch_animator', 'source_renderer_show_landing_state_input.previous_launching', 'source_renderer_show_landing_state_input.previous_land_time', 'source_renderer_show_landing_state_input.previous_camerascale', 'source_renderer_show_landing_state_input.previous_targetscale', 'source_renderer_show_landing_state_result.ops', 'source_renderer_show_landing_state_result.launch_animator', 'source_renderer_show_landing_state_result.launching', 'source_renderer_show_landing_state_result.land_time', 'source_renderer_show_landing_state_result.camerascale', 'source_renderer_show_landing_state_result.targetscale', 'source_renderer_show_landing_state_result.launch_duration_called', 'source_renderer_show_landing_state_result.begin_launch_called', 'source_renderer_show_landing_state_result.zoom_launch_called', 'source_renderer_show_landing_state_result.thrown_error', 'source_renderer_show_landing_state_result.thrown_stage']


class C08RendererShowLandingTests(unittest.TestCase):
    def test_c08_renderer_show_landing_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.showLanding(LaunchAnimator)', ledger['N2914']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2914']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_show_landing_state', ledger['N2914']['godot_owner'])
        self.assertIn('/root/C08RendererShowLandingProof', ledger['N2914']['runtime_proof'])
        for name in ['test_c08_renderer_show_landing_registration', 'test_all_c08_renderer_show_landing_input_evidence_is_exact', 'test_renderer_show_landing_state', 'test_reference_graph_and_actual_c08_renderer_show_landing']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2914']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_show_landing_state'))
        self.assertTrue(ledger['N2914']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2914']['deferred_exprs']))

    def test_all_c08_renderer_show_landing_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_show_landing_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2914']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_show_landing_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_show_landing_state(', state)
        self.assertLess(state.index('static func source_renderer_get_land_time_in_state('), state.index('static func source_renderer_show_landing_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_show_landing(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererShowLandingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_SHOW_LANDING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
