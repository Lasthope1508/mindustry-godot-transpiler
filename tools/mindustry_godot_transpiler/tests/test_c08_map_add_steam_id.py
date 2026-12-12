import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapAddSteamIdProof.gd'

PROOF_KEYS = ['tags_put', 'editor_tags_put', 'saved_ok', 'event_fired', 'save_throw_logged', 'event_after_throw', 'overwrite_existing', 'input_not_mutated']

EXPECTED_EXPRS = ['    public void addSteamID(String id){', '        tags.put("steamid", id);', '        editor.tags.put("steamid", id);', '            ui.editor.save();', '            Log.err(e);', '        Events.fire(new MapPublishEvent());']

INPUT_SYMBOLS = ['source_map_add_steam_id_input.tags', 'source_map_add_steam_id_input.editor_tags', 'source_map_add_steam_id_input.id', 'source_map_add_steam_id_input.editor_save_throws', 'source_map_add_steam_id_result.tags', 'source_map_add_steam_id_result.editor_tags', 'source_map_add_steam_id_result.editor_saved', 'source_map_add_steam_id_result.log_error', 'source_map_add_steam_id_result.map_publish_event_fired']


class C08MapAddSteamIdTests(unittest.TestCase):
    def test_c08_map_add_steam_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.addSteamID(String)', ledger['N2730']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2730']['source_symbols'])
        self.assertIn('SourceMapState.source_map_add_steam_id_state', ledger['N2730']['godot_owner'])
        self.assertIn('/root/C08MapAddSteamIdProof', ledger['N2730']['runtime_proof'])
        for name in ['test_c08_map_add_steam_id_registration', 'test_all_c08_map_add_steam_id_input_evidence_is_exact', 'test_map_add_steam_id_state', 'test_reference_graph_and_actual_c08_map_add_steam_id']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2730']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_add_steam_id_state'))
        self.assertTrue(ledger['N2730']['deferred_exprs'])

    def test_all_c08_map_add_steam_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_add_steam_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2730']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_add_steam_id_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_get_steam_id_state('), state_text.index('static func source_map_add_steam_id_state('))
        self.assertLess(state_text.index('static func source_map_add_steam_id_state('), state_text.index('static func source_map_remove_steam_id_state('))
        self.assertIn('static func source_map_add_steam_id_state(tags: Dictionary, editor_tags: Dictionary, id: String, editor_save_throws: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_add_steam_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapAddSteamIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_ADD_STEAM_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
