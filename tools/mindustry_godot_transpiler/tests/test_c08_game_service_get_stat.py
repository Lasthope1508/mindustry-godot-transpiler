import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCEGAMESERVICESTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
C08GAMESERVICEGETSTATPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GameServiceGetStatProof.gd'

PROOF_KEYS = [
    "get_stat_returns_def",
    "get_stat_returns_zero_def",
    "get_stat_returns_negative_def",
    "get_stat_result_is_int",
    "get_stat_returns_one_key_envelope",
    "get_stat_result_has_stat_key",
    "get_stat_deterministic",
    "get_stat_not_null",
]

EXPECTED_EXPRS = [
    "    public int getStat(String name, int def){",
    "        return def;",
    "public class GameService{",
]

INPUT_SYMBOLS = [
    "source_game_service_get_stat_state_input.def",
    "source_game_service_get_stat_state_result.stat",
]


class C08GameServiceGetStatTests(unittest.TestCase):
    def test_c08_game_service_get_stat_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # GameService.getStat(String, int) is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'GameService.getStat(String, int)',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceGameServiceState.source_game_service_get_stat_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08GameServiceGetStatProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_game_service_get_stat_registration',
            'test_all_c08_game_service_get_stat_input_evidence_is_exact',
            'test_game_service_get_stat_state',
            'test_reference_graph_and_actual_c08_game_service_get_stat',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_get_stat_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_game_service_get_stat_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_get_stat_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/GameService.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_game_service_get_stat_state(self):
        state = SOURCEGAMESERVICESTATE_STATE.read_text(encoding='utf-8')
        #     public int getStat(String name, int def){
        #         return def;
        #     }
        self.assertIn('static func source_game_service_get_stat_state(def: int) -> Dictionary:', state)
        self.assertIn('return {"stat": def}', state)
        self.assertLess(
            state.index('static func source_game_service_is_achieved_state('),
            state.index('static func source_game_service_get_stat_state('),
        )
        self.assertLess(
            state.index('static func source_game_service_get_stat_state('),
            state.index('static func source_game_service_campaign_state('),
        )
        proof = C08GAMESERVICEGETSTATPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_game_service_get_stat(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GameServiceGetStatProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAME_SERVICE_GET_STAT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
