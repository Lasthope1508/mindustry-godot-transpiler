import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlInitProof.gd'

PROOF_KEYS = ['rpc_always', 'no_dialog_when_unchanged', 'double_post_nesting', 'dialog_setup_order', 'countdown_label', 'countdown_expiry_exit', 'cancel_button_exit', 'ok_button']

EXPECTED_EXPRS = ['        platform.updateRPC();', '        if(Core.settings.getBool("uiscalechanged", false)){', '            Core.app.post(() -> Core.app.post(() -> {', '                BaseDialog dialog = new BaseDialog("@confirm");', '                dialog.setFillParent(true);', '                float[] countdown = {60 * 11};', '                    Core.settings.put("uiscale", 100);', '                    Core.settings.put("uiscalechanged", false);', '                    dialog.hide();', '                dialog.cont.label(() -> {', '                    if(countdown[0] <= 0){', '                        exit.run();', '                    return Core.bundle.format("uiscale.reset", (int)((countdown[0] -= Time.delta) / 60f));', '                }).pad(10f).expand().center();', '                dialog.buttons.defaults().size(200f, 60f);', '                dialog.buttons.button("@uiscale.cancel", exit);', '                dialog.buttons.button("@ok", () -> {', '                dialog.show();']

INPUT_SYMBOLS = ['source_control_init_state_input.uiscale_changed', 'source_control_init_state_input.delta', 'source_control_init_state_result.ops', 'source_control_init_state_result.dialog_shown', 'source_control_init_state_result.countdown_after', 'source_control_init_state_result.label_seconds', 'source_control_init_state_result.exit_ops', 'source_control_init_state_result.ok_ops']


class C08ControlInitTests(unittest.TestCase):
    def test_c08_control_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.init()', ledger['N2838']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2838']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_init_state', ledger['N2838']['godot_owner'])
        self.assertIn('/root/C08ControlInitProof', ledger['N2838']['runtime_proof'])
        for name in ['test_c08_control_init_registration', 'test_all_c08_control_init_input_evidence_is_exact', 'test_control_init_state', 'test_reference_graph_and_actual_c08_control_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2838']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameHeadlessState.source_control_init_state'))
        self.assertTrue(ledger['N2838']['deferred_exprs'])

    def test_all_c08_control_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2838']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_control_init_state(uiscale_changed: bool, delta: float) -> Dictionary:', state)
        self.assertLess(state.index('static func source_control_resume_state('), state.index('source_control_init_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
