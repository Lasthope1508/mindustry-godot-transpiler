import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesUpdateProof.gd'

PROOF_KEYS = ['upd_playtime_accumulates', 'upd_campaign_stats_playtime', 'upd_paused_dialog_blocks', 'upd_first_timestamp_no_change', 'upd_autosave_fires', 'upd_autosave_threshold_strict', 'upd_disable_save_keeps_time', 'upd_save_throws_still_resets']

EXPECTED_EXPRS = ['    public void update(){', '        && !(state.isPaused() && Core.scene.hasDialog())){', '                long change = Time.timeSinceMillis(lastTimestamp);', '                    state.getPlanet().stats().playtime += change;', '            if(time > Core.settings.getInt("saveinterval") * 60 && !Vars.disableSave){', '                Time.runTask(3f, () -> saving = false);']

INPUT_SYMBOLS = ['source_saves_update_state_input.current_present', 'source_saves_update_state_input.is_game', 'source_saves_update_state_input.is_paused', 'source_saves_update_state_input.has_dialog', 'source_saves_update_state_input.last_timestamp', 'source_saves_update_state_input.now_millis', 'source_saves_update_state_input.total_playtime', 'source_saves_update_state_input.is_campaign', 'source_saves_update_state_input.planet_stats_playtime', 'source_saves_update_state_input.game_over', 'source_saves_update_state_input.is_autosave', 'source_saves_update_state_input.time', 'source_saves_update_state_input.delta', 'source_saves_update_state_input.save_interval', 'source_saves_update_state_input.disable_save', 'source_saves_update_state_input.save_throws', 'source_saves_update_state_input.error', 'source_saves_update_state_result.total_playtime', 'source_saves_update_state_result.planet_stats_playtime', 'source_saves_update_state_result.last_timestamp', 'source_saves_update_state_result.time', 'source_saves_update_state_result.saving', 'source_saves_update_state_result.ops']


class C08SavesUpdateTests(unittest.TestCase):
    def test_c08_saves_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.update()', ledger['N2811']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2811']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_update_state', ledger['N2811']['godot_owner'])
        self.assertIn('/root/C08SavesUpdateProof', ledger['N2811']['runtime_proof'])
        for name in ['test_c08_saves_update_registration', 'test_all_c08_saves_update_input_evidence_is_exact', 'test_saves_update_state', 'test_reference_graph_and_actual_c08_saves_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2811']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_update_state'))
        self.assertTrue(ledger['N2811']['deferred_exprs'])

    def test_all_c08_saves_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2811']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_update_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_saves_get_current_state('), state_text.index('static func source_saves_update_state('))
        self.assertLess(state_text.index('static func source_saves_update_state('), state_text.index('static func source_saves_get_total_playtime_state('))
        self.assertIn('static func source_saves_update_state(current_present: bool, is_game: bool, is_paused: bool, has_dialog: bool, last_timestamp: int, now_millis: int, total_playtime: int, is_campaign: bool, planet_stats_playtime: int, game_over: bool, is_autosave: bool, time: float, delta: float, save_interval: int, disable_save: bool, save_throws: bool, error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
