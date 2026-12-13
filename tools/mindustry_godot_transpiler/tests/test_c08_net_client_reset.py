import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientResetProof.gd'

PROOF_KEYS = ['ops_order', 'fields_reset', 'removed_cleared_in_place', 'client_loaded_false', 'connecting_true', 'quiet_flags_cleared', 'state_identity', 'other_fields_kept']

EXPECTED_EXPRS = ['    private void reset(){', '        net.setClientLoaded(false);', '        removed.clear();', '        timeoutTime = 0f;', '        connecting = true;', '        quietReset = false;', '        quiet = false;', '        lastSent = 0;', '        lastSnapshotTimestamp = 0;', '        Groups.clear();', '        ui.chatfrag.clearMessages();']

INPUT_SYMBOLS = ['source_net_client_reset_input.state', 'source_net_client_reset_result.state', 'source_net_client_reset_result.ops', 'source_net_client_reset_result.removed_ids']


class C08NetClientResetTests(unittest.TestCase):
    def test_c08_net_client_reset_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.reset()', ledger['N2755']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2755']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_reset_state', ledger['N2755']['godot_owner'])
        self.assertIn('/root/C08NetClientResetProof', ledger['N2755']['runtime_proof'])
        for name in ['test_c08_net_client_reset_registration', 'test_all_c08_net_client_reset_input_evidence_is_exact', 'test_net_client_reset_state', 'test_reference_graph_and_actual_c08_net_client_reset']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2755']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_reset_state'))
        self.assertTrue(ledger['N2755']['deferred_exprs'])

    def test_all_c08_net_client_reset_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_reset_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2755']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_reset_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_finish_connecting_state('), state_text.index('static func source_net_client_reset_state('))
        self.assertLess(state_text.index('static func source_net_client_reset_state('), state_text.index('static func source_net_client_begin_connecting_state('))
        self.assertIn('static func source_net_client_reset_state(state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_reset(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientResetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_RESET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
