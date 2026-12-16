import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlCreatePlayerProof.gd'

PROOF_KEYS = ['cp_locale_default_substituted', 'cp_locale_kept', 'cp_locale_case_sensitive', 'cp_mobile_input', 'cp_desktop_input', 'cp_add_only_in_game', 'cp_event_always_last', 'cp_name_color_passthrough']

EXPECTED_EXPRS = ['    void createPlayer(){', '        player = Player.create();', '        player.name = Core.settings.getString("name");', '        String locale = Core.settings.getString("locale");', '        player.locale = locale;', '        player.color.set(Core.settings.getInt("color-0"));', '            input = new MobileInput();', '            input = new DesktopInput();', '        if(state.isGame()){', '            player.add();', '        Events.on(ClientLoadEvent.class, e -> input.add());']

INPUT_SYMBOLS = ['source_control_create_player_state_input.player_name', 'source_control_create_player_state_input.locale_setting', 'source_control_create_player_state_input.default_locale', 'source_control_create_player_state_input.color_int', 'source_control_create_player_state_input.mobile', 'source_control_create_player_state_input.is_game', 'source_control_create_player_state_result.ops', 'source_control_create_player_state_result.player', 'source_control_create_player_state_result.input_kind', 'source_control_create_player_state_result.player_added']


class ControlCreatePlayerTests(unittest.TestCase):
    def test_c08_control_create_player_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.createPlayer()', ledger['N2813']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2813']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_create_player_state', ledger['N2813']['godot_owner'])
        self.assertIn('/root/C08ControlCreatePlayerProof', ledger['N2813']['runtime_proof'])
        for name in ['test_c08_control_create_player_registration', 'test_all_c08_control_create_player_input_evidence_is_exact', 'test_control_create_player_state', 'test_reference_graph_and_actual_c08_control_create_player']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2813']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_create_player_state'))
        self.assertTrue(ledger['N2813']['deferred_exprs'])

    def test_all_c08_control_create_player_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_create_player_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2813']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_create_player_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_check_auto_unlocks_state('), state_text.index('static func source_control_create_player_state('))
        self.assertLess(state_text.index('static func source_control_create_player_state('), state_text.index('static func source_control_set_input_state('))
        self.assertIn('static func source_control_create_player_state(player_name: String, locale_setting: String, default_locale: String, color_int: int, mobile: bool, is_game: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_create_player(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlCreatePlayerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_CREATE_PLAYER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
