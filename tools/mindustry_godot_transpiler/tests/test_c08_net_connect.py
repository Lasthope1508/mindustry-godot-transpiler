import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetConnectProof.gd'

PROOF_KEYS = ['clear_first', 'event_before_provider', 'success_fields', 'already_active_show_error', 'already_active_no_provider', 'provider_throw_show_error', 'provider_throw_fields_untouched', 'error_null_on_success']

EXPECTED_EXPRS = ['    public void connect(String ip, int port, Runnable success){', '        streams.clear();', '        currentStream = null;', '            if(!active){', '                Events.fire(new ClientServerConnectEvent(ip, port));', '                provider.connectClient(ip, port, success);', '                active = true;', '                server = false;', '                throw new IOException("alreadyconnected");', '            showError(e);']

INPUT_SYMBOLS = ['source_net_connect_state_input.ip', 'source_net_connect_state_input.port', 'source_net_connect_state_input.success', 'source_net_connect_state_input.active', 'source_net_connect_state_input.provider_throws', 'source_net_connect_state_result.ops', 'source_net_connect_state_result.active', 'source_net_connect_state_result.server', 'source_net_connect_state_result.error']


class C08NetConnectTests(unittest.TestCase):
    def test_c08_net_connect_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.connect(String,int,Runnable)', ledger['N2897']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2897']['source_symbols'])
        self.assertIn('SourceNetState.source_net_connect_state', ledger['N2897']['godot_owner'])
        self.assertIn('/root/C08NetConnectProof', ledger['N2897']['runtime_proof'])
        for name in ['test_c08_net_connect_registration', 'test_all_c08_net_connect_input_evidence_is_exact', 'test_net_connect_state', 'test_reference_graph_and_actual_c08_net_connect']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2897']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_connect_state'))
        self.assertTrue(ledger['N2897']['deferred_exprs'])
        self.assertTrue(any('showError' in d for d in ledger['N2897']['deferred_exprs']))

    def test_all_c08_net_connect_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_connect_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2897']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_connect_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_connect_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_connect(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetConnectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CONNECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
