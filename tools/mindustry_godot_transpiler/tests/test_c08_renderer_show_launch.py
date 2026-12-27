import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererShowLaunchProof.gd'

PROOF_KEYS = ['happy_path_hides_then_assigns', 'hide_config_throw_stops_all', 'hide_plan_throw_keeps_fields', 'hide_inv_throw_keeps_fields', 'null_land_core_npe_after_hides_assign', 'duration_throw_keeps_land_time', 'begin_launch_throw_after_assign', 'camerascale_untouched_float32']

EXPECTED_EXPRS = ['    public void showLaunch(LaunchAnimator landCore){', '        control.input.planConfig.hide();', '        control.input.inv.hide();', '        launching = true;', '        landCore.beginLaunch(true);']

INPUT_SYMBOLS = ['source_renderer_show_launch_state_input.land_core', 'source_renderer_show_launch_state_input.hide_config_throws', 'source_renderer_show_launch_state_input.hide_plan_config_throws', 'source_renderer_show_launch_state_input.hide_inv_throws', 'source_renderer_show_launch_state_input.launch_duration', 'source_renderer_show_launch_state_input.launch_duration_throws', 'source_renderer_show_launch_state_input.begin_launch_throws', 'source_renderer_show_launch_state_input.previous_launch_animator', 'source_renderer_show_launch_state_input.previous_launching', 'source_renderer_show_launch_state_input.previous_land_time', 'source_renderer_show_launch_state_input.previous_camerascale', 'source_renderer_show_launch_state_input.previous_targetscale', 'source_renderer_show_launch_state_result.ops', 'source_renderer_show_launch_state_result.launch_animator', 'source_renderer_show_launch_state_result.launching', 'source_renderer_show_launch_state_result.land_time', 'source_renderer_show_launch_state_result.camerascale', 'source_renderer_show_launch_state_result.targetscale', 'source_renderer_show_launch_state_result.hide_config_called', 'source_renderer_show_launch_state_result.hide_plan_config_called', 'source_renderer_show_launch_state_result.hide_inv_called', 'source_renderer_show_launch_state_result.launch_duration_called', 'source_renderer_show_launch_state_result.begin_launch_called', 'source_renderer_show_launch_state_result.thrown_error', 'source_renderer_show_launch_state_result.thrown_stage']


class C08RendererShowLaunchTests(unittest.TestCase):
    def test_c08_renderer_show_launch_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Renderer.showLaunch(LaunchAnimator)', ledger['N2915']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2915']['source_symbols'])
        self.assertIn('SourceRendererState.source_renderer_show_launch_state', ledger['N2915']['godot_owner'])
        self.assertIn('/root/C08RendererShowLaunchProof', ledger['N2915']['runtime_proof'])
        for name in ['test_c08_renderer_show_launch_registration', 'test_all_c08_renderer_show_launch_input_evidence_is_exact', 'test_renderer_show_launch_state', 'test_reference_graph_and_actual_c08_renderer_show_launch']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2915']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceRendererState.source_renderer_show_launch_state'))
        self.assertTrue(ledger['N2915']['deferred_exprs'])
        self.assertTrue(any('owned' in d.lower() for d in ledger['N2915']['deferred_exprs']))

    def test_all_c08_renderer_show_launch_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_show_launch_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2915']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_show_launch_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_renderer_show_launch_state(', state)
        self.assertLess(state.index('static func source_renderer_show_landing_state('), state.index('static func source_renderer_show_launch_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_show_launch(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererShowLaunchProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_SHOW_LAUNCH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
