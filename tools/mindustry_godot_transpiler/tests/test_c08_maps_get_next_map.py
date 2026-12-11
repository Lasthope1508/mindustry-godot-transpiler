import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsGetNextMapProof.gd'

PROOF_KEYS = ['get_next_map_override_wins', 'get_next_map_override_cleared', 'get_next_map_shuffler_wins', 'get_next_map_shuffle_mode_fallback', 'get_next_map_null_shuffler_result', 'get_next_map_null_mode_result', 'get_next_map_cleared_on_fallback', 'get_next_map_two_key_envelope']

EXPECTED_EXPRS = ['    public @Nullable Map getNextMap(Gamemode mode, @Nullable Map previous){', '        if(nextMapOverride != null){', '            Map next = nextMapOverride;', '            nextMapOverride = null;', '            return next;', '        if(shuffler != null) return shuffler.next(mode, previous);', '        return shuffleMode.next(mode, previous);', 'public class Maps{']

INPUT_SYMBOLS = ['source_maps_get_next_map_input.next_map_override', 'source_maps_get_next_map_input.shuffler_present', 'source_maps_get_next_map_input.shuffler_next', 'source_maps_get_next_map_input.shuffle_mode_next', 'source_maps_get_next_map_result.next_map', 'source_maps_get_next_map_result.next_map_override']


class C08MapsGetNextMapTests(unittest.TestCase):
    def test_c08_maps_get_next_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.getNextMap(Gamemode, Map)', ledger['N2679']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2679']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_get_next_map_state', ledger['N2679']['godot_owner'])
        self.assertIn('/root/C08MapsGetNextMapProof', ledger['N2679']['runtime_proof'])
        for name in ['test_c08_maps_get_next_map_registration', 'test_all_c08_maps_get_next_map_input_evidence_is_exact', 'test_maps_get_next_map_state', 'test_reference_graph_and_actual_c08_maps_get_next_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2679']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_get_next_map_state'))
        self.assertTrue(ledger['N2679']['deferred_exprs'])

    def test_all_c08_maps_get_next_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_get_next_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2679']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_get_next_map_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_maps_get_shuffle_mode_state('), state_text.index('static func source_maps_get_next_map_state('))
        self.assertLess(state_text.index('static func source_maps_get_next_map_state('), state_text.index('static func source_maps_all_state('))
        self.assertIn('static func source_maps_get_next_map_state(next_map_override: Variant, shuffler_present: bool, shuffler_next: Variant, shuffle_mode_next: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_get_next_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsGetNextMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_GET_NEXT_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
