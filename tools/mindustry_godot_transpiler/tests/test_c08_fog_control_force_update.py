import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlForceUpdateProof.gd'

PROOF_KEYS = ['force_sets_dynamic_and_pushes', 'force_packs_event_fields', 'force_rounds_radius_half_up', 'force_no_static_fog_no_push', 'force_rules_fog_off_noop', 'force_missing_team_noop', 'force_null_fog_throws', 'force_input_fog_not_mutated']
EXPECTED_EXPRS = ['    public void forceUpdate(Team team, Building build){', '        if(state.rules.fog && fog[team.id] != null){', '            fog[team.id].dynamicUpdated = true;', '            if(state.rules.staticFog){', '                synchronized(staticEvents){', '                    pushEvent(FogEvent.get(build.tile.x, build.tile.y, Mathf.round(build.fogRadius()), build.team.id), false);']
SYMBOLS = ['source_fog_control_force_update_state_input.team_id', 'source_fog_control_force_update_state_input.build_team_id', 'source_fog_control_force_update_state_input.tile_x', 'source_fog_control_force_update_state_input.tile_y', 'source_fog_control_force_update_state_input.fog_radius', 'source_fog_control_force_update_state_input.rules_fog', 'source_fog_control_force_update_state_input.rules_static_fog', 'source_fog_control_force_update_state_input.headless', 'source_fog_control_force_update_state_input.player_team_id', 'source_fog_control_force_update_state_input.fog', 'source_fog_control_force_update_state_input.fog_present', 'source_fog_control_force_update_state_input.static_events', 'source_fog_control_force_update_state_result.throws', 'source_fog_control_force_update_state_result.dynamic_updated', 'source_fog_control_force_update_state_result.pushed', 'source_fog_control_force_update_state_result.event', 'source_fog_control_force_update_state_result.handled', 'source_fog_control_force_update_state_result.fog', 'source_fog_control_force_update_state_result.fog_present', 'source_fog_control_force_update_state_result.static_events']


class C08FogControlForceUpdateTests(unittest.TestCase):
    def test_c08_fog_control_force_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.forceUpdate(Team, Building)', ledger['N2740']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2740']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_force_update_state', ledger['N2740']['godot_owner'])
        self.assertIn('/root/C08FogControlForceUpdateProof', ledger['N2740']['runtime_proof'])
        for name in ['test_c08_fog_control_force_update_registration', 'test_all_c08_fog_control_force_update_input_evidence_is_exact', 'test_fog_control_force_update_state', 'test_reference_graph_and_actual_c08_fog_control_force_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2740']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameState.source_fog_control_force_update_state'))
        self.assertTrue(ledger['N2740']['deferred_exprs'])

    def test_all_c08_fog_control_force_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_force_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2740']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_force_update_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_fog_control_force_update_state(', state)
        self.assertLess(state.index('static func source_fog_control_push_event_state('), state.index('static func source_fog_control_force_update_state('))
        self.assertLess(state.index('static func source_fog_control_force_update_state('), state.index('static func source_fog_control_should_write_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_force_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlForceUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_FORCE_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
