import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldReloaderBeginProof.gd'

PROOF_KEYS = ['began_noop_keeps_state', 'server_clears_and_collects_nonlocal', 'server_ops_order', 'server_sets_flags', 'client_resets_net_and_logic', 'client_keeps_stale_players', 'nonclient_logic_only', 'empty_group_server']

EXPECTED_EXPRS = ["        //don't begin twice", '        if(began) return;', '        if(wasServer = net.server()){', '            players.clear();', '            for(Player p : Groups.player){', '                if(p.isLocal()) continue;', '                players.add(p);', '                p.clearUnit();', '            Call.worldDataBegin();', '                net.reset();']

INPUT_SYMBOLS = ['source_world_reloader_begin_state_input.began', 'source_world_reloader_begin_state_input.was_server', 'source_world_reloader_begin_state_input.players', 'source_world_reloader_begin_state_input.group_players', 'source_world_reloader_begin_state_input.net_server', 'source_world_reloader_begin_state_input.net_client', 'source_world_reloader_begin_state_result.ops', 'source_world_reloader_begin_state_result.began', 'source_world_reloader_begin_state_result.was_server', 'source_world_reloader_begin_state_result.players', 'source_world_reloader_begin_state_result.net_server_evaluated', 'source_world_reloader_begin_state_result.net_client_evaluated']


class C08WorldReloaderBeginTests(unittest.TestCase):
    def test_c08_world_reloader_begin_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('WorldReloader.begin()', ledger['N2906']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2906']['source_symbols'])
        self.assertIn('SourceNetState.source_world_reloader_begin_state', ledger['N2906']['godot_owner'])
        self.assertIn('/root/C08WorldReloaderBeginProof', ledger['N2906']['runtime_proof'])
        for name in ['test_c08_world_reloader_begin_registration', 'test_all_c08_world_reloader_begin_input_evidence_is_exact', 'test_world_reloader_begin_state', 'test_reference_graph_and_actual_c08_world_reloader_begin']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2906']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_world_reloader_begin_state'))
        self.assertTrue(ledger['N2906']['deferred_exprs'])
        self.assertTrue(any('never reset' in d for d in ledger['N2906']['deferred_exprs']))

    def test_all_c08_world_reloader_begin_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_world_reloader_begin_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/WorldReloader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2906']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_reloader_begin_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_world_reloader_begin_state(', state)
        self.assertLess(state.index('static func source_net_server_vote_session_check_pass_state('), state.index('static func source_world_reloader_begin_state('))
        self.assertLess(state.index('static func source_world_reloader_begin_state('), state.index('static func source_world_reloader_end_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_reloader_begin(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldReloaderBeginProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_RELOADER_BEGIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
