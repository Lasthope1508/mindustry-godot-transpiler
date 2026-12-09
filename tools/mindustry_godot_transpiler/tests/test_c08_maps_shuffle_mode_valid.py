import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsShuffleModeValidProof.gd'

PROOF_KEYS = ['shuffle_valid_survival_pvp_map', 'shuffle_valid_survival_clean_map', 'shuffle_valid_pvp_custom_map', 'shuffle_valid_pvp_nonpvp_map', 'shuffle_valid_unknown_mode', 'shuffle_valid_one_key_envelope', 'shuffle_valid_deterministic', 'shuffle_valid_stateless_across_calls']

EXPECTED_EXPRS = ['        private static boolean valid(Gamemode mode, Map map){', '            boolean pvp = !map.custom && Structs.contains(pvpMaps, map.file.nameWithoutExtension());', '            if(mode == Gamemode.survival || mode == Gamemode.attack || mode == Gamemode.sandbox) return !pvp;', '            if(mode == Gamemode.pvp) return map.custom || pvp;', '            return true;', '    public enum ShuffleMode implements MapProvider{']


class C08MapsShuffleModeValidTests(unittest.TestCase):
    def test_c08_maps_shuffle_mode_valid_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Maps.ShuffleMode.valid(Gamemode, Map) (maps/Maps.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'Maps.ShuffleMode.valid(Gamemode, Map)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_maps_shuffle_mode_valid_state_input.mode_name', 'source_maps_shuffle_mode_valid_state_input.map_custom', 'source_maps_shuffle_mode_valid_state_input.map_file_name', 'source_maps_shuffle_mode_valid_state_input.pvp_maps', 'source_maps_shuffle_mode_valid_state_result.valid']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceMapsState.source_maps_shuffle_mode_valid_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapsShuffleModeValidProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_maps_shuffle_mode_valid_registration', 'test_all_c08_maps_shuffle_mode_valid_input_evidence_is_exact', 'test_maps_shuffle_mode_valid_state', 'test_reference_graph_and_actual_c08_maps_shuffle_mode_valid']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_maps_shuffle_mode_valid_state_input.mode_name', 'source_maps_shuffle_mode_valid_state_input.map_custom', 'source_maps_shuffle_mode_valid_state_input.map_file_name', 'source_maps_shuffle_mode_valid_state_input.pvp_maps', 'source_maps_shuffle_mode_valid_state_result.valid']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_shuffle_mode_valid_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_maps_shuffle_mode_valid_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_maps_shuffle_mode_valid_state_input.mode_name', 'source_maps_shuffle_mode_valid_state_input.map_custom', 'source_maps_shuffle_mode_valid_state_input.map_file_name', 'source_maps_shuffle_mode_valid_state_input.pvp_maps', 'source_maps_shuffle_mode_valid_state_result.valid']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_shuffle_mode_valid_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_shuffle_mode_valid_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Maps.ShuffleMode.valid(Gamemode, Map) (maps/Maps.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_maps_shuffle_mode_valid_state(mode_name: String, map_custom: bool, map_file_name: String, pvp_maps: Array) -> Dictionary:', state_text)
        self.assertIn('return {"valid": not pvp}', state_text)
        self.assertLess(state_text.index('static func source_maps_by_name_state'), state_text.index('static func source_maps_shuffle_mode_valid_state'))
        self.assertLess(state_text.index('static func source_maps_shuffle_mode_valid_state'), state_text.index('static func source_maps_shuffle_mode_next_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_shuffle_mode_valid(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsShuffleModeValidProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_SHUFFLE_MODE_VALID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
