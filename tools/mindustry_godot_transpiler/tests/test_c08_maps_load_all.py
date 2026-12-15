import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsLoadAllProof.gd'

PROOF_KEYS = ['default_paths_folder', 'custom_ext_case', 'custom_throw_continues', 'workshop_steamid', 'mod_assigned', 'default_throw_wraps', 'achievement_before_load', 'ops_order']

EXPECTED_EXPRS = ['    public void load(){', '                Fi file = Core.files.internal((useDefaultFolder ? "maps/default/" : "maps/") + name + "." + mapExtension);', '                if(file.extension().equalsIgnoreCase(mapExtension)){', '                Log.err("Failed to load custom map file \'@\'!", file);', '                Achievement.downloadMapWorkshop.complete();', '                map.tags.put("steamid", file.parent().name());', '        mods.listFiles("maps", (mod, file) -> {']

INPUT_SYMBOLS = ['source_maps_load_all_state_input.default_names', 'source_maps_load_all_state_input.custom_files', 'source_maps_load_all_state_result.ops', 'source_maps_load_all_state_result.loaded']


class C08MapsLoadAllTests(unittest.TestCase):
    def test_c08_maps_load_all_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.load()', ledger['N2803']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2803']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_load_all_state', ledger['N2803']['godot_owner'])
        self.assertIn('/root/C08MapsLoadAllProof', ledger['N2803']['runtime_proof'])
        for name in ['test_c08_maps_load_all_registration', 'test_all_c08_maps_load_all_input_evidence_is_exact', 'test_maps_load_all_state', 'test_reference_graph_and_actual_c08_maps_load_all']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2803']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_load_all_state'))
        self.assertTrue(ledger['N2803']['deferred_exprs'])

    def test_all_c08_maps_load_all_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_load_all_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2803']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_load_all_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_load_all_state(', state)
        self.assertLess(state.index('static func source_maps_load_internal_map_state('), state.index('static func source_maps_load_all_state('))
        self.assertLess(state.index('static func source_maps_load_all_state('), state.index('static func source_maps_reload_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_load_all(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsLoadAllProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_LOAD_ALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
