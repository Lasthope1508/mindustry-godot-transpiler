import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientEffectDataProof.gd'

PROOF_KEYS = ['fired_basic', 'null_guard', 'data_identity', 'color_identity', 'null_data_fires', 'xy_kept', 'effect_identity', 'rotation_kept']

EXPECTED_EXPRS = ['    public static void effect(Effect effect, float x, float y, float rotation, Color color, Object data){', '        if(effect == null) return;', '        effect.at(x, y, rotation, color, data);']

INPUT_SYMBOLS = ['source_net_client_effect_data_input.effect', 'source_net_client_effect_data_input.x', 'source_net_client_effect_data_input.y', 'source_net_client_effect_data_input.rotation', 'source_net_client_effect_data_input.color', 'source_net_client_effect_data_input.data', 'source_net_client_effect_data_result.fired', 'source_net_client_effect_data_result.effect', 'source_net_client_effect_data_result.x', 'source_net_client_effect_data_result.y', 'source_net_client_effect_data_result.rotation', 'source_net_client_effect_data_result.color', 'source_net_client_effect_data_result.data']


class C08NetClientEffectDataTests(unittest.TestCase):
    def test_c08_net_client_effect_data_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.effect(Effect, float, float, float, Color, Object)', ledger['N2732']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2732']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_effect_data_state', ledger['N2732']['godot_owner'])
        self.assertIn('/root/C08NetClientEffectDataProof', ledger['N2732']['runtime_proof'])
        for name in ['test_c08_net_client_effect_data_registration', 'test_all_c08_net_client_effect_data_input_evidence_is_exact', 'test_net_client_effect_data_state', 'test_reference_graph_and_actual_c08_net_client_effect_data']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2732']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_effect_data_state'))
        self.assertTrue(ledger['N2732']['deferred_exprs'])

    def test_all_c08_net_client_effect_data_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_effect_data_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2732']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_effect_data_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_effect_state('), state_text.index('static func source_net_client_effect_data_state('))
        self.assertLess(state_text.index('static func source_net_client_effect_data_state('), state_text.index('static func source_net_client_effect_reliable_state('))
        self.assertIn('static func source_net_client_effect_data_state(effect: Variant, x: float, y: float, rotation: float, color: Variant, data: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_effect_data(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientEffectDataProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_EFFECT_DATA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
