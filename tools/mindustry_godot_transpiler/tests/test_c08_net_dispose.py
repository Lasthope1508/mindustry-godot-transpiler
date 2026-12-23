import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetDisposeProof.gd'

PROOF_KEYS = ['provider_dispose_op', 'server_cleared', 'active_cleared', 'single_op', 'three_keys', 'deterministic', 'fresh_ops_each_call', 'no_close_server_op']

EXPECTED_EXPRS = ['        provider.dispose();', '        active = false;']

INPUT_SYMBOLS = ['source_net_dispose_state_result.ops', 'source_net_dispose_state_result.server', 'source_net_dispose_state_result.active']


class C08NetDisposeTests(unittest.TestCase):
    def test_c08_net_dispose_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.dispose()', ledger['N2892']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2892']['source_symbols'])
        self.assertIn('SourceNetState.source_net_dispose_state', ledger['N2892']['godot_owner'])
        self.assertIn('/root/C08NetDisposeProof', ledger['N2892']['runtime_proof'])
        for name in ['test_c08_net_dispose_registration', 'test_all_c08_net_dispose_input_evidence_is_exact', 'test_net_dispose_state', 'test_reference_graph_and_actual_c08_net_dispose']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2892']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_dispose_state'))
        self.assertTrue(ledger['N2892']['deferred_exprs'])
        self.assertTrue(any('provider.dispose' in d for d in ledger['N2892']['deferred_exprs']))

    def test_all_c08_net_dispose_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_dispose_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2892']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_dispose_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_dispose_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_dispose(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetDisposeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_DISPOSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
