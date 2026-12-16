import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlUpdateStaticProof.gd'

PROOF_KEYS = ['static_circle_applied', 'static_null_data_skipped', 'static_events_cleared', 'static_multiple_events_same_team', 'static_radius_zero', 'static_clipped_edge', 'static_fog_null_throws', 'static_fog_null_no_events_ok']

EXPECTED_EXPRS = ['    void updateStatic(){', '            int size = staticEvents.size;', '                long event = staticEvents.items[i];', '                int x = FogEvent.x(event), y = FogEvent.y(event), rad = FogEvent.radius(event), team = FogEvent.team(event);', '                var data = fog[team];', '                if(data != null){', '                    circle(data.staticData, x, y, rad);', '            staticEvents.clear();']

INPUT_SYMBOLS = ['source_fog_control_update_static_state_input.fog', 'source_fog_control_update_static_state_input.fog_present', 'source_fog_control_update_static_state_input.static_events', 'source_fog_control_update_static_state_input.ww', 'source_fog_control_update_static_state_input.wh', 'source_fog_control_update_static_state_result.fog', 'source_fog_control_update_static_state_result.static_events', 'source_fog_control_update_static_state_result.applied', 'source_fog_control_update_static_state_result.throws']


class C08FogControlUpdateStaticTests(unittest.TestCase):
    def test_c08_fog_control_update_static_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.updateStatic()', ledger['N2810']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2810']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_update_static_state', ledger['N2810']['godot_owner'])
        self.assertIn('/root/C08FogControlUpdateStaticProof', ledger['N2810']['runtime_proof'])
        for name in ['test_c08_fog_control_update_static_registration', 'test_all_c08_fog_control_update_static_input_evidence_is_exact', 'test_fog_control_update_static_state', 'test_reference_graph_and_actual_c08_fog_control_update_static']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2810']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_update_static_state'))
        self.assertTrue(ledger['N2810']['deferred_exprs'])

    def test_all_c08_fog_control_update_static_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_update_static_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2810']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_update_static_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_fog_control_force_update_state('), state_text.index('static func source_fog_control_update_static_state('))
        self.assertLess(state_text.index('static func source_fog_control_update_static_state('), state_text.index('static func source_fog_control_update_dynamic_state('))
        self.assertIn('static func source_fog_control_update_static_state(fog: Dictionary, fog_present: bool, static_events: Array, ww: int, wh: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_update_static(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlUpdateStaticProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_UPDATE_STATIC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
