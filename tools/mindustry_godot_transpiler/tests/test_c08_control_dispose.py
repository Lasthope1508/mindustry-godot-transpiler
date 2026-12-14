import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlDisposeProof.gd'

PROOF_KEYS = ['control_dispose_full_save', 'control_dispose_guard_short_circuit', 'control_dispose_net_client_blocks', 'control_dispose_menu_blocks', 'control_dispose_save_throw_skips_force', 'control_dispose_music_order_duplicates', 'control_dispose_net_dispose_last', 'control_dispose_no_music']

EXPECTED_EXPRS = ['    public void dispose(){', '                SaveIO.save(control.saves.getCurrent().file);', '                settings.forceSave();', '                Log.info("Saved on exit.");', '            }catch(Throwable t){', '                Log.err(t);', '        for(Music music : assets.getAll(Music.class, new Seq<>())){', '            music.stop();', '        net.dispose();']

INPUT_SYMBOLS = ['source_control_dispose_state_input.saves_present', 'source_control_dispose_state_input.current_present', 'source_control_dispose_state_input.autosave', 'source_control_dispose_state_input.net_client', 'source_control_dispose_state_input.is_menu', 'source_control_dispose_state_input.game_over', 'source_control_dispose_state_input.save_file', 'source_control_dispose_state_input.save_throws', 'source_control_dispose_state_input.error', 'source_control_dispose_state_input.music_tokens', 'source_control_dispose_state_result.ops', 'source_control_dispose_state_result.saved', 'source_control_dispose_state_result.guard_evaluated', 'source_control_dispose_state_result.music_stopped']


class C08ControlDisposeTests(unittest.TestCase):
    def test_c08_control_dispose_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.dispose()', ledger['N2764']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2764']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_dispose_state', ledger['N2764']['godot_owner'])
        self.assertIn('/root/C08ControlDisposeProof', ledger['N2764']['runtime_proof'])
        for name in ['test_c08_control_dispose_registration', 'test_all_c08_control_dispose_input_evidence_is_exact', 'test_control_dispose_state', 'test_reference_graph_and_actual_c08_control_dispose']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2764']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameHeadlessState.source_control_dispose_state'))
        self.assertTrue(ledger['N2764']['deferred_exprs'])

    def test_all_c08_control_dispose_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_dispose_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2764']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_dispose_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_control_dispose_state(saves_present: bool, current_present: bool, autosave: bool, net_client: bool, is_menu: bool, game_over: bool, save_file: Variant, save_throws: bool, error: Variant, music_tokens: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_control_dispose_state("),
            state.index("static func source_control_pause_state("),
        )
        self.assertLess(
            state.index("static func source_control_is_high_score_state("),
            state.index("static func source_control_dispose_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_dispose(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlDisposeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_DISPOSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
