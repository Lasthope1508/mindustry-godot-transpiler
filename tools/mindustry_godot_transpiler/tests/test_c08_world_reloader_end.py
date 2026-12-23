import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldReloaderEndProof.gd'

PROOF_KEYS = ['not_server_noop', 'skips_null_con', 'admin_preserved', 'ops_order_no_pvp', 'pvp_assigns_team_with_all_players', 'pvp_not_evaluated_without_con', 'end_keeps_began_and_players', 'duplicate_players_processed_twice']

EXPECTED_EXPRS = ['        if(wasServer){', '            for(Player p : players){', '                if(p.con == null) continue;', '                boolean wasAdmin = p.admin;', '                p.reset();', '                p.admin = wasAdmin;', '                if(state.rules.pvp){', '                    p.team(netServer.assignTeam(p, new SeqIterable<>(players)));', '                netServer.sendWorldAndAssets(p);']

INPUT_SYMBOLS = ['source_world_reloader_end_state_input.was_server', 'source_world_reloader_end_state_input.began', 'source_world_reloader_end_state_input.players', 'source_world_reloader_end_state_input.pvp', 'source_world_reloader_end_state_result.ops', 'source_world_reloader_end_state_result.processed', 'source_world_reloader_end_state_result.skipped', 'source_world_reloader_end_state_result.admin_after', 'source_world_reloader_end_state_result.teams', 'source_world_reloader_end_state_result.pvp_evaluated', 'source_world_reloader_end_state_result.began', 'source_world_reloader_end_state_result.was_server', 'source_world_reloader_end_state_result.players']


class C08WorldReloaderEndTests(unittest.TestCase):
    def test_c08_world_reloader_end_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('WorldReloader.end()', ledger['N2906']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2906']['source_symbols'])
        self.assertIn('SourceNetState.source_world_reloader_end_state', ledger['N2906']['godot_owner'])
        self.assertIn('/root/C08WorldReloaderEndProof', ledger['N2906']['runtime_proof'])
        for name in ['test_c08_world_reloader_end_registration', 'test_all_c08_world_reloader_end_input_evidence_is_exact', 'test_world_reloader_end_state', 'test_reference_graph_and_actual_c08_world_reloader_end']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2906']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_world_reloader_end_state'))
        self.assertTrue(ledger['N2906']['deferred_exprs'])
        self.assertTrue(any('SeqIterable' in d for d in ledger['N2906']['deferred_exprs']))

    def test_all_c08_world_reloader_end_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_world_reloader_end_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/WorldReloader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2906']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_reloader_end_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_world_reloader_end_state(', state)
        self.assertLess(state.index('static func source_world_reloader_begin_state('), state.index('static func source_world_reloader_end_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_reloader_end(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldReloaderEndProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_RELOADER_END_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
