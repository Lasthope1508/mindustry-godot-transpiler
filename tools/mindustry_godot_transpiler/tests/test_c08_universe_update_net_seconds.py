import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseUpdateNetSecondsProof.gd'

PROOF_KEYS = ['positive_value', 'zero_value', 'negative_value', 'one_value', 'large_value', 'min_int_value', 'overwrite_semantics', 'exact_int_return']

EXPECTED_EXPRS = ['    public void updateNetSeconds(int value){', '        netSeconds = value;', '    }']

INPUT_SYMBOLS = ['source_universe_update_net_seconds_input.value', 'source_universe_update_net_seconds_result.net_seconds']


class C08UniverseUpdateNetSecondsTests(unittest.TestCase):
    def test_c08_universe_update_net_seconds_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.updateNetSeconds(int)', ledger['N2722']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2722']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_update_net_seconds_state', ledger['N2722']['godot_owner'])
        self.assertIn('/root/C08UniverseUpdateNetSecondsProof', ledger['N2722']['runtime_proof'])
        for name in ['test_c08_universe_update_net_seconds_registration', 'test_all_c08_universe_update_net_seconds_input_evidence_is_exact', 'test_universe_update_net_seconds_state', 'test_reference_graph_and_actual_c08_universe_update_net_seconds']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2722']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_net_seconds_state'))
        self.assertTrue(ledger['N2722']['deferred_exprs'])

    def test_all_c08_universe_update_net_seconds_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_net_seconds_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2722']['exact_exprs'], expr)

    def test_universe_update_net_seconds_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_universe_get_last_loadout_state('), state_text.index('static func source_universe_update_net_seconds_state('))
        self.assertLess(state_text.index('static func source_universe_update_net_seconds_state('), state_text.index('static func source_universe_seconds_mod_state('))
        self.assertIn('static func source_universe_update_net_seconds_state(value: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_update_net_seconds(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseUpdateNetSecondsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_UPDATE_NET_SECONDS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
