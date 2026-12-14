import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientGetUsidProof.gd'

PROOF_KEYS = ['net_client_get_usid_ops', 'net_client_get_usid_slash_strip', 'net_client_get_usid_cached', 'net_client_get_usid_generated_stored', 'net_client_get_usid_key', 'net_client_get_usid_keys', 'net_client_get_usid_repeatable', 'net_client_get_usid_not_empty']

EXPECTED_EXPRS = ['    String getUsid(String ip){', '        if(ip.contains("/")){', '            ip = ip.substring(ip.indexOf("/") + 1);', '        if(Core.settings.getString("usid-" + ip, null) != null){', '            return Core.settings.getString("usid-" + ip, null);', '            byte[] bytes = new byte[8];', '            new Rand().nextBytes(bytes);', '            String result = new String(Base64Coder.encode(bytes));', '            Core.settings.put("usid-" + ip, result);']

INPUT_SYMBOLS = ['source_net_client_get_usid_state_input.ip', 'source_net_client_get_usid_state_input.cached', 'source_net_client_get_usid_state_input.generated', 'source_net_client_get_usid_state_result.ops', 'source_net_client_get_usid_state_result.key', 'source_net_client_get_usid_state_result.usid', 'source_net_client_get_usid_state_result.stored']


class C08NetClientGetUsidTests(unittest.TestCase):
    def test_c08_net_client_get_usid_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.getUsid(String)', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_get_usid_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08NetClientGetUsidProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_net_client_get_usid_registration', 'test_all_c08_net_client_get_usid_input_evidence_is_exact', 'test_net_client_get_usid_state', 'test_reference_graph_and_actual_c08_net_client_get_usid']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_client_get_usid_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_net_client_get_usid_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_get_usid_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_get_usid_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_client_get_usid_state(ip: String, cached: Variant, generated: String) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_net_client_add_removed_entity_state("),
            state.index("static func source_net_client_get_usid_state("),
        )
        self.assertLess(
            state.index("static func source_net_client_get_usid_state("),
            state.index("static func source_net_server_add_packet_handler_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_get_usid(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientGetUsidProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_GET_USID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
