import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsByNameProof.gd'

PROOF_KEYS = ['by_name_found', 'by_name_missing_is_null', 'by_name_first_wins', 'by_name_empty_list_is_null', 'by_name_one_key_envelope', 'by_name_case_sensitive', 'by_name_deterministic', 'by_name_stateless_across_calls']

EXPECTED_EXPRS = ['    public Map byName(String name){', '        return maps.find(m -> m.name().equals(name));', 'public class Maps{']


class C08MapsByNameTests(unittest.TestCase):
    def test_c08_maps_by_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Maps.byName(String) (maps/Maps.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'Maps.byName(String)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_maps_by_name_state_input.map_name', 'source_maps_by_name_state_input.maps', 'source_maps_by_name_state_result.map']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceMapsState.source_maps_by_name_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapsByNameProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_maps_by_name_registration', 'test_all_c08_maps_by_name_input_evidence_is_exact', 'test_maps_by_name_state', 'test_reference_graph_and_actual_c08_maps_by_name']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_maps_by_name_state_input.map_name', 'source_maps_by_name_state_input.maps', 'source_maps_by_name_state_result.map']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_by_name_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_maps_by_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_maps_by_name_state_input.map_name', 'source_maps_by_name_state_input.maps', 'source_maps_by_name_state_result.map']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_by_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_by_name_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Maps.byName(String) (maps/Maps.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_maps_by_name_state(map_name: String, maps: Array) -> Dictionary:', state_text)
        self.assertIn('return {"map": entry}', state_text)
        self.assertLess(state_text.index('static func source_maps_get_shuffle_mode_state'), state_text.index('static func source_maps_by_name_state'))
        self.assertLess(state_text.index('static func source_maps_by_name_state'), state_text.index('static func source_maps_shuffle_mode_valid_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_by_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsByNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_BY_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
