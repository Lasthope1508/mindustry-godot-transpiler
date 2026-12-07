import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GAME_SERVICE_STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
ENABLED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GameServiceEnabledProof.gd'

PROOF_KEYS = [
    'enabled_returns_false',
    'enabled_result_is_bool',
    'enabled_is_bool_not_int',
    'enabled_returns_one_key_envelope',
    'enabled_result_has_enabled_key',
    'enabled_deterministic',
    'enabled_stateless_across_calls',
    'enabled_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean enabled(){',
    '        return false;',
    'public class GameService{',
]


class C08GameServiceEnabledTests(unittest.TestCase):
    def test_c08_game_service_enabled_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # GameService.enabled() (GameService.java:50-52)
        # is the first of the three bundled Tier A
        # singles of N2610 (C8-26 SLOT-A5):
        #     public boolean enabled(){
        #         return false;
        #     }
        # A base-class constant: the base service is
        # never enabled; the Steam subclass overrides
        # it. The GD function takes no input and
        # returns the constant false in a one-key
        # envelope. `return false;` is a generic
        # literal (quoted by ~90 slices) -- NOT a
        # twin: only the decl+return pair decides,
        # and this pair is empty in the ledger.
        self.assertIn(
            'GameService.enabled()',
            ledger['N2610']['java_method'],
        )
        self.assertIn(
            'source_game_service_enabled_state_result.enabled',
            ledger['N2610']['source_symbols'],
        )
        self.assertIn(
            'SourceGameServiceState.source_game_service_enabled_state',
            ledger['N2610']['godot_owner'],
        )
        self.assertIn(
            '/root/C08GameServiceEnabledProof',
            ledger['N2610']['runtime_proof'],
        )
        for name in [
            'test_c08_game_service_enabled_registration',
            'test_all_c08_game_service_enabled_input_evidence_is_exact',
            'test_game_service_enabled_state',
            'test_reference_graph_and_actual_c08_game_service_enabled',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2610']['tests'])
        for symbol_name in [
            'source_game_service_enabled_state_result.enabled',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_enabled_state'))
        self.assertTrue(ledger['N2610']['deferred_exprs'])

    def test_all_c08_game_service_enabled_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_game_service_enabled_state_result.enabled',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_enabled_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/GameService.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2610']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_game_service_enabled_state(self):
        game_service_state = GAME_SERVICE_STATE.read_text(encoding='utf-8')
        # GameService.enabled() (GameService.java:50-52)
        # returns the constant false -- the base
        # service default, overridden by the Steam
        # subclass. The GD function takes no input
        # and returns false in a one-key envelope.
        # The GD function is the only function in
        # the new SourceGameServiceState.gd file.
        self.assertIn('static func source_game_service_enabled_state() -> Dictionary:', game_service_state)
        self.assertIn('return {"enabled": false}', game_service_state)
        # The proof drives the zero-param function
        # and pins the constant false (a real bool,
        # never an int).
        proof = ENABLED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_game_service_enabled(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GameServiceEnabledProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAME_SERVICE_ENABLED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
