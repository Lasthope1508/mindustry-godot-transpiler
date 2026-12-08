import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCEGAMESERVICESTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
C08GAMESERVICECAMPAIGNPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GameServiceCampaignProof.gd'

PROOF_KEYS = [
    "campaign_true_passthrough",
    "campaign_false_passthrough",
    "campaign_result_is_bool",
    "campaign_is_bool_not_int",
    "campaign_returns_one_key_envelope",
    "campaign_result_has_campaign_key",
    "campaign_deterministic",
    "campaign_not_null",
]

EXPECTED_EXPRS = [
    "    private boolean campaign(){",
    "        return Vars.state.isCampaign();",
    "public class GameService{",
]

INPUT_SYMBOLS = [
    "source_game_service_campaign_state_input.is_campaign",
    "source_game_service_campaign_state_result.campaign",
]


class C08GameServiceCampaignTests(unittest.TestCase):
    def test_c08_game_service_campaign_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # GameService.campaign() is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'GameService.campaign()',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceGameServiceState.source_game_service_campaign_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08GameServiceCampaignProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_game_service_campaign_registration',
            'test_all_c08_game_service_campaign_input_evidence_is_exact',
            'test_game_service_campaign_state',
            'test_reference_graph_and_actual_c08_game_service_campaign',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_campaign_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_game_service_campaign_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_campaign_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/GameService.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_game_service_campaign_state(self):
        state = SOURCEGAMESERVICESTATE_STATE.read_text(encoding='utf-8')
        #     private boolean campaign(){
        #         return Vars.state.isCampaign();
        #     }
        self.assertIn('static func source_game_service_campaign_state(is_campaign: bool) -> Dictionary:', state)
        self.assertIn('return {"campaign": is_campaign}', state)
        self.assertLess(
            state.index('static func source_game_service_get_stat_state('),
            state.index('static func source_game_service_campaign_state('),
        )
        self.assertLess(
            state.index('static func source_game_service_campaign_state('),
            state.index('static func source_sstat_get_state('),
        )
        proof = C08GAMESERVICECAMPAIGNPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_game_service_campaign(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GameServiceCampaignProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAME_SERVICE_CAMPAIGN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
