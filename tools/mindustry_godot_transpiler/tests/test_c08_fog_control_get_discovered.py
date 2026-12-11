import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlGetDiscoveredProof.gd'

PROOF_KEYS = ['get_discovered_present', 'get_discovered_identity', 'get_discovered_fog_null', 'get_discovered_team_missing', 'get_discovered_empty_fog', 'get_discovered_input_unmutated', 'get_discovered_second_team', 'get_discovered_one_key']

EXPECTED_EXPRS = ['    public @Nullable Bits getDiscovered(Team team){', '        return fog == null || fog[team.id] == null ? null : fog[team.id].staticData;', 'public final class FogControl implements CustomChunk{']

INPUT_SYMBOLS = ['source_fog_control_get_discovered_input.fog', 'source_fog_control_get_discovered_input.fog_present', 'source_fog_control_get_discovered_input.team_id', 'source_fog_control_get_discovered_result.static_data']


class C08FogControlGetDiscoveredTests(unittest.TestCase):
    def test_c08_fog_control_get_discovered_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.getDiscovered(Team)', ledger['N2692']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2692']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_get_discovered_state', ledger['N2692']['godot_owner'])
        self.assertIn('/root/C08FogControlGetDiscoveredProof', ledger['N2692']['runtime_proof'])
        for name in ['test_c08_fog_control_get_discovered_registration', 'test_all_c08_fog_control_get_discovered_input_evidence_is_exact', 'test_fog_control_get_discovered_state', 'test_reference_graph_and_actual_c08_fog_control_get_discovered']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2692']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_get_discovered_state'))
        self.assertTrue(ledger['N2692']['deferred_exprs'])

    def test_all_c08_fog_control_get_discovered_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_get_discovered_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2692']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_get_discovered_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_attack_indicators_list_state('), state_text.index('static func source_fog_control_get_discovered_state('))
        self.assertIn('static func source_fog_control_get_discovered_state(fog: Dictionary, fog_present: bool, team_id: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_get_discovered(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlGetDiscoveredProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_GET_DISCOVERED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
