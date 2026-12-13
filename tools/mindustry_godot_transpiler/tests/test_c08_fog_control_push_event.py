import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlPushEventProof.gd'

PROOF_KEYS = ['push_unpacks_event_fields', 'push_queues_and_handles_own_team', 'push_other_team_not_handled', 'push_skip_render_not_handled', 'push_headless_not_handled', 'push_no_static_fog_noop', 'push_appends_in_order', 'push_input_queue_not_mutated']
EXPECTED_EXPRS = ['    void pushEvent(long event, boolean skipRender){', '        if(!state.rules.staticFog) return;', '        staticEvents.add(event);', '        if(!skipRender && !headless && FogEvent.team(event) == Vars.player.team().id){', '            renderer.fog.handleEvent(event);']
SYMBOLS = ['source_fog_control_push_event_state_input.event', 'source_fog_control_push_event_state_input.skip_render', 'source_fog_control_push_event_state_input.static_fog', 'source_fog_control_push_event_state_input.headless', 'source_fog_control_push_event_state_input.player_team_id', 'source_fog_control_push_event_state_input.static_events', 'source_fog_control_push_event_state_result.event', 'source_fog_control_push_event_state_result.event_x', 'source_fog_control_push_event_state_result.event_y', 'source_fog_control_push_event_state_result.event_radius', 'source_fog_control_push_event_state_result.event_team', 'source_fog_control_push_event_state_result.added', 'source_fog_control_push_event_state_result.handled', 'source_fog_control_push_event_state_result.static_events']


class C08FogControlPushEventTests(unittest.TestCase):
    def test_c08_fog_control_push_event_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.pushEvent(long, boolean)', ledger['N2740']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2740']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_push_event_state', ledger['N2740']['godot_owner'])
        self.assertIn('/root/C08FogControlPushEventProof', ledger['N2740']['runtime_proof'])
        for name in ['test_c08_fog_control_push_event_registration', 'test_all_c08_fog_control_push_event_input_evidence_is_exact', 'test_fog_control_push_event_state', 'test_reference_graph_and_actual_c08_fog_control_push_event']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2740']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameState.source_fog_control_push_event_state'))
        self.assertTrue(ledger['N2740']['deferred_exprs'])

    def test_all_c08_fog_control_push_event_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_push_event_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2740']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_push_event_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_fog_control_push_event_state(', state)
        self.assertLess(state.index('static func source_fog_control_stop_state('), state.index('static func source_fog_control_push_event_state('))
        self.assertLess(state.index('static func source_fog_control_push_event_state('), state.index('static func source_fog_control_force_update_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_push_event(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlPushEventProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_PUSH_EVENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
