import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcNetProviderArcConnectionCloseProof.gd'

PROOF_KEYS = ['connected_closes', 'closed_reason', 'connected_flag', 'disconnected_noop', 'disconnected_flag', 'empty_ops_when_disconnected', 'deterministic', 'fresh_ops_each_call']

EXPECTED_EXPRS = ['        public void close(){', '            if(connection.isConnected()) connection.close(DcReason.closed);']

INPUT_SYMBOLS = ['source_arc_net_provider_arc_connection_close_state_input.connected', 'source_arc_net_provider_arc_connection_close_state_result.ops', 'source_arc_net_provider_arc_connection_close_state_result.closed']


class C08ArcNetProviderArcConnectionCloseTests(unittest.TestCase):
    def test_c08_arc_net_provider_arc_connection_close_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('N2893', ledger)
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2893']['source_symbols'])
        self.assertIn('SourceNetState.source_arc_net_provider_arc_connection_close_state', ledger['N2893']['godot_owner'])
        self.assertIn('/root/C08ArcNetProviderArcConnectionCloseProof', ledger['N2893']['runtime_proof'])
        for name in ['test_c08_arc_net_provider_arc_connection_close_registration', 'test_all_c08_arc_net_provider_arc_connection_close_input_evidence_is_exact', 'test_arc_net_provider_arc_connection_close_state', 'test_reference_graph_and_actual_c08_arc_net_provider_arc_connection_close']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2893']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_arc_net_provider_arc_connection_close_state'))
        self.assertTrue(ledger['N2893']['deferred_exprs'])
        self.assertTrue(any('DcReason' in d for d in ledger['N2893']['deferred_exprs']))

    def test_all_c08_arc_net_provider_arc_connection_close_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_net_provider_arc_connection_close_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2893']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_net_provider_arc_connection_close_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_arc_net_provider_arc_connection_close_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_net_provider_arc_connection_close(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcNetProviderArcConnectionCloseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_NET_PROVIDER_ARC_CONNECTION_CLOSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
