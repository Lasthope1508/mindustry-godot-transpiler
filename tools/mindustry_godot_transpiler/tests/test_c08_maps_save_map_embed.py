import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsSaveMapEmbedProof.gd'

PROOF_KEYS = ['no_name_throws', 'other_disposed_removed', 'find_file_new', 'teams_dedupe_spawns', 'headless_skips_preview', 'write_map_throw_wraps', 'preview_submit_ops', 'add_sort_last']

EXPECTED_EXPRS = ['    public Map saveMap(ObjectMap<String, String> baseTags, boolean embedAssets){', '            if(name == null) throw new IllegalArgumentException("Can\'t save a map with no name. How did this happen?");', '            Map other = maps.find(m -> m.name().equals(name));', '            fogControl.resetFog();', '            MapIO.writeMap(file, map, embedAssets);', '                            map.teams.add(tile.getTeamID());', '            maps.add(map);', '            maps.sort();']

INPUT_SYMBOLS = ['source_maps_save_map_embed_state_input.base_tags', 'source_maps_save_map_embed_state_input.maps', 'source_maps_save_map_embed_state_result.ops', 'source_maps_save_map_embed_state_result.map']


class C08MapsSaveMapEmbedTests(unittest.TestCase):
    def test_c08_maps_save_map_embed_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.saveMap(ObjectMap<String, String>, boolean)', ledger['N2803']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2803']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_save_map_embed_state', ledger['N2803']['godot_owner'])
        self.assertIn('/root/C08MapsSaveMapEmbedProof', ledger['N2803']['runtime_proof'])
        for name in ['test_c08_maps_save_map_embed_registration', 'test_all_c08_maps_save_map_embed_input_evidence_is_exact', 'test_maps_save_map_embed_state', 'test_reference_graph_and_actual_c08_maps_save_map_embed']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2803']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_save_map_embed_state'))
        self.assertTrue(ledger['N2803']['deferred_exprs'])

    def test_all_c08_maps_save_map_embed_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_save_map_embed_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2803']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_save_map_embed_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_save_map_embed_state(', state)
        self.assertLess(state.index('static func source_maps_save_map_state('), state.index('static func source_maps_save_map_embed_state('))
        self.assertLess(state.index('static func source_maps_save_map_embed_state('), state.index('static func source_maps_import_map_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_save_map_embed(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsSaveMapEmbedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_SAVE_MAP_EMBED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
