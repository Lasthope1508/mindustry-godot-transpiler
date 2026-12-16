import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerUpdateProof.gd'

PROOF_KEYS = ['su_menu_closing_task', 'su_closing_already_no_retrigger', 'su_headless_no_closing', 'su_pvp_waiting_pauses', 'su_pvp_resume_when_flagged', 'su_pvp_no_resume_unflagged', 'su_waiting_equals_paused_no_set', 'su_non_pvp_syncs_unchecked']

EXPECTED_EXPRS = ['    public void update(){', '        if(!headless && !closing && net.server() && state.isMenu()){', '            ui.loadfrag.show("@server.closing");', '                boolean waiting = isWaitingForPlayers(), paused = state.isPaused();', '            sync();']

INPUT_SYMBOLS = ['source_net_server_update_state_input.state', 'source_net_server_update_state_input.headless', 'source_net_server_update_state_input.net_server', 'source_net_server_update_state_input.is_menu', 'source_net_server_update_state_input.is_game', 'source_net_server_update_state_input.pvp', 'source_net_server_update_state_input.pvp_auto_pause', 'source_net_server_update_state_input.waiting', 'source_net_server_update_state_input.paused', 'source_net_server_update_state_result.ops', 'source_net_server_update_state_result.state', 'source_net_server_update_state_result.waiting_checked']


class NetServerUpdateTests(unittest.TestCase):
    def test_c08_net_server_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.update()', ledger['N2815']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2815']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_update_state', ledger['N2815']['godot_owner'])
        self.assertIn('/root/C08NetServerUpdateProof', ledger['N2815']['runtime_proof'])
        for name in ['test_c08_net_server_update_registration', 'test_all_c08_net_server_update_input_evidence_is_exact', 'test_net_server_update_state', 'test_reference_graph_and_actual_c08_net_server_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2815']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_update_state'))
        self.assertTrue(ledger['N2815']['deferred_exprs'])

    def test_all_c08_net_server_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2815']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_update_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_server_connect_confirm_state('), state_text.index('static func source_net_server_update_state('))
        self.assertLess(state_text.index('static func source_net_server_update_state('), state_text.index('static func source_net_server_build_health_update_state('))
        self.assertIn('static func source_net_server_update_state(state: Dictionary, headless: bool, net_server: bool, is_menu: bool, is_game: bool, pvp: bool, pvp_auto_pause: bool, waiting: bool, paused: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
