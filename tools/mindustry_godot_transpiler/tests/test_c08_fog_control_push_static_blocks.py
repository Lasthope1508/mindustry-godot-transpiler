import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlPushStaticBlocksProof.gd'

PROOF_KEYS = ['push_creates_fog_and_teams', 'push_skips_no_radius_flag', 'push_event_packed', 'push_initial_skips_render', 'push_noninitial_handled_player', 'push_static_fog_off_still_creates', 'push_existing_team_not_recreated', 'push_headless_no_handle']

EXPECTED_EXPRS = ['    void pushStaticBlocks(boolean initial){', '        if(fog == null) fog = new FogData[256];', '            for(var build : Groups.build){', '                if(build.block.flags.contains(BlockFlag.hasFogRadius)){', '                    if(fog[build.team.id] == null){', '                        fog[build.team.id] = new FogData();', '                    pushEvent(FogEvent.get(build.tile.x, build.tile.y, Mathf.round(build.fogRadius()), build.team.id), initial);']

INPUT_SYMBOLS = ['source_fog_control_push_static_blocks_state_input.initial', 'source_fog_control_push_static_blocks_state_input.fog', 'source_fog_control_push_static_blocks_state_input.fog_present', 'source_fog_control_push_static_blocks_state_input.builds', 'source_fog_control_push_static_blocks_state_input.static_fog', 'source_fog_control_push_static_blocks_state_input.headless', 'source_fog_control_push_static_blocks_state_input.player_team_id', 'source_fog_control_push_static_blocks_state_input.static_events', 'source_fog_control_push_static_blocks_state_result.fog', 'source_fog_control_push_static_blocks_state_result.fog_present', 'source_fog_control_push_static_blocks_state_result.static_events', 'source_fog_control_push_static_blocks_state_result.pushed_events', 'source_fog_control_push_static_blocks_state_result.created_teams', 'source_fog_control_push_static_blocks_state_result.handled']


class C08FogControlPushStaticBlocksTests(unittest.TestCase):
    def test_c08_fog_control_push_static_blocks_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.pushStaticBlocks(boolean)', ledger['N2810']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2810']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_push_static_blocks_state', ledger['N2810']['godot_owner'])
        self.assertIn('/root/C08FogControlPushStaticBlocksProof', ledger['N2810']['runtime_proof'])
        for name in ['test_c08_fog_control_push_static_blocks_registration', 'test_all_c08_fog_control_push_static_blocks_input_evidence_is_exact', 'test_fog_control_push_static_blocks_state', 'test_reference_graph_and_actual_c08_fog_control_push_static_blocks']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2810']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_push_static_blocks_state'))
        self.assertTrue(ledger['N2810']['deferred_exprs'])

    def test_all_c08_fog_control_push_static_blocks_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_push_static_blocks_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2810']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_push_static_blocks_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_fog_control_stop_state('), state_text.index('static func source_fog_control_push_static_blocks_state('))
        self.assertLess(state_text.index('static func source_fog_control_push_static_blocks_state('), state_text.index('static func source_fog_control_push_event_state('))
        self.assertIn('static func source_fog_control_push_static_blocks_state(initial: bool, fog: Dictionary, fog_present: bool, builds: Array, static_fog: bool, headless: bool, player_team_id: int, static_events: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_push_static_blocks(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlPushStaticBlocksProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_PUSH_STATIC_BLOCKS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
