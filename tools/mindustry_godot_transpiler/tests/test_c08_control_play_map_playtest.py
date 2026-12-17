import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlPlayMapPlaytestProof.gd'

PROOF_KEYS = ['load_and_order', 'playtest_flag_sets_map', 'sector_editor_cleared', 'save_create_guard', 'save_name_format', 'invalid_playtest_resume', 'dialog_to_front', 'invalid_non_playtest_no_resume']

EXPECTED_EXPRS = ['    public void playMap(Map map, Rules rules, boolean playtest){', '        ui.loadAnd(() -> {', '            world.loadMap(map, rules);', '            state.rules = rules;', '            if(playtest) state.playtestingMap = map;', '            state.rules.sector = null;', '            state.rules.editor = false;', '            logic.play();', '            if(settings.getBool("savecreate") && !world.isInvalidMap() && !playtest){', '                control.saves.addSave(map.name() + " " + new SimpleDateFormat("MMM dd h:mm", Locale.getDefault()).format(new Date()));', '            Events.fire(Trigger.newGame);', '            if(world.isInvalidMap() && playtest){', '                Dialog current = scene.getDialog();', '                ui.editor.resumeAfterPlaytest(map);', '                if(current != null){', '                    current.update(current::toFront);']

INPUT_SYMBOLS = ['source_control_play_map_playtest_state_input.map', 'source_control_play_map_playtest_state_input.rules', 'source_control_play_map_playtest_state_input.playtest', 'source_control_play_map_playtest_state_input.context', 'source_control_play_map_playtest_state_result.ops', 'source_control_play_map_playtest_state_result.playtesting_map', 'source_control_play_map_playtest_state_result.sector', 'source_control_play_map_playtest_state_result.editor', 'source_control_play_map_playtest_state_result.save_added', 'source_control_play_map_playtest_state_result.resumed']


class C08ControlPlayMapPlaytestTests(unittest.TestCase):
    def test_c08_control_play_map_playtest_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.playMap(Map,Rules,boolean)', ledger['N2838']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2838']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_play_map_playtest_state', ledger['N2838']['godot_owner'])
        self.assertIn('/root/C08ControlPlayMapPlaytestProof', ledger['N2838']['runtime_proof'])
        for name in ['test_c08_control_play_map_playtest_registration', 'test_all_c08_control_play_map_playtest_input_evidence_is_exact', 'test_control_play_map_playtest_state', 'test_reference_graph_and_actual_c08_control_play_map_playtest']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2838']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_map_playtest_state'))
        self.assertTrue(ledger['N2838']['deferred_exprs'])

    def test_all_c08_control_play_map_playtest_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_map_playtest_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2838']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_play_map_playtest_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_control_play_map_playtest_state(map: Variant, rules: Variant, playtest: bool, context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_control_play_map_state('), state.index('source_control_play_map_playtest_state('))
        self.assertLess(state.index('source_control_play_map_playtest_state('), state.index('static func source_control_play_sector_single_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_play_map_playtest(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlPlayMapPlaytestProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_PLAY_MAP_PLAYTEST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
