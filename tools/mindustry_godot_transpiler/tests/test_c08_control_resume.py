import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlResumeProof.gd'

PROOF_KEYS = ['paused_resumes', 'was_paused_blocks', 'playing_no_set', 'menu_no_set', 'setting_off_blocks', 'net_active_blocks', 'pause_disabled_blocks', 'background_always_cleared']

EXPECTED_EXPRS = ['    public void resume(){', '        if(state.is(State.paused) && !wasPaused && settings.getBool("backgroundpause", true) && !net.active() && !state.rules.pauseDisabled){', '            state.set(State.playing);', '        backgroundPaused = false;']

INPUT_SYMBOLS = ['source_control_resume_input.state_name', 'source_control_resume_input.was_paused', 'source_control_resume_input.background_pause', 'source_control_resume_input.net_active', 'source_control_resume_input.pause_disabled', 'source_control_resume_input.background_paused', 'source_control_resume_result.state_name', 'source_control_resume_result.state_set', 'source_control_resume_result.background_paused']


class C08ControlResumeTests(unittest.TestCase):
    def test_c08_control_resume_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.resume()', ledger['N2730']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2730']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_resume_state', ledger['N2730']['godot_owner'])
        self.assertIn('/root/C08ControlResumeProof', ledger['N2730']['runtime_proof'])
        for name in ['test_c08_control_resume_registration', 'test_all_c08_control_resume_input_evidence_is_exact', 'test_control_resume_state', 'test_reference_graph_and_actual_c08_control_resume']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2730']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_resume_state'))
        self.assertTrue(ledger['N2730']['deferred_exprs'])

    def test_all_c08_control_resume_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_resume_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2730']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_resume_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_pause_state('), state_text.index('static func source_control_resume_state('))
        self.assertIn('static func source_control_resume_state(state_name: String, was_paused: bool, background_pause: bool, net_active: bool, pause_disabled: bool, background_paused: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_resume(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlResumeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_RESUME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
