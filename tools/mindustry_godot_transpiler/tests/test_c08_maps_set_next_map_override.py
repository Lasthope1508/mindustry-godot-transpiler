import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsSetNextMapOverrideProof.gd'

PROOF_KEYS = ['map_stored', 'map_identity', 'state_identity', 'other_field_kept', 'null_clears', 'two_keys', 'overwrite', 'state_size_kept']

EXPECTED_EXPRS = ['public class Maps{', '    public void setNextMapOverride(Map nextMapOverride){', '        this.nextMapOverride = nextMapOverride;']

INPUT_SYMBOLS = ['source_maps_set_next_map_override_input.next_map_override', 'source_maps_set_next_map_override_input.state', 'source_maps_set_next_map_override_result.state', 'source_maps_set_next_map_override_result.next_map_override']


class C08MapsSetNextMapOverrideTests(unittest.TestCase):
    def test_c08_maps_set_next_map_override_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.setNextMapOverride(Map)', ledger['N2699']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2699']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_set_next_map_override_state', ledger['N2699']['godot_owner'])
        self.assertIn('/root/C08MapsSetNextMapOverrideProof', ledger['N2699']['runtime_proof'])
        for name in ['test_c08_maps_set_next_map_override_registration', 'test_all_c08_maps_set_next_map_override_input_evidence_is_exact', 'test_maps_set_next_map_override_state', 'test_reference_graph_and_actual_c08_maps_set_next_map_override']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2699']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_set_next_map_override_state'))
        self.assertTrue(ledger['N2699']['deferred_exprs'])

    def test_all_c08_maps_set_next_map_override_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_set_next_map_override_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2699']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_set_next_map_override_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_maps_set_next_map_override_state(next_map_override: Variant, state: Dictionary) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_maps_set_map_provider_state('), state_text.index('static func source_maps_set_next_map_override_state('))
        self.assertLess(state_text.index('static func source_maps_set_next_map_override_state('), state_text.index('static func source_maps_get_next_map_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_set_next_map_override(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsSetNextMapOverrideProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_SET_NEXT_MAP_OVERRIDE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
