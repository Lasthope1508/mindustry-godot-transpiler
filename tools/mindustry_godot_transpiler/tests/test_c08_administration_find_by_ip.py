import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMINISTRATION_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationFindByIPProof.gd'

PROOF_KEYS = [
    'find_by_ip_returns_first_match',
    'find_by_ip_returns_null_when_absent',
    'find_by_ip_returns_one_key_envelope',
    'find_by_ip_result_has_player_info_key',
    'find_by_ip_deterministic',
    'find_by_ip_stateless_across_calls',
    'find_by_ip_envelope_keys_exact',
    'find_by_ip_empty_input_null',
]

EXPECTED_EXPRS = [
    '    public PlayerInfo findByIP(String ip){',
    '            if(info.ips.contains(ip, false)){',
    '                return info;',
    '        return null;',
    'public class Administration{',
]


class C08AdministrationFindByIPTests(unittest.TestCase):
    def test_c08_administration_find_by_ip_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.findByIP(String) (Administration.java:446-452) is
        # one of the six bundled methods of N2660
        # (batch C8-36 SLOT-B9, Tier B). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Administration.findByIP(String)',
            ledger['N2660']['java_method'],
        )
        for symbol_name in [
                'source_administration_find_by_ip_state_input.player_infos',
                'source_administration_find_by_ip_state_input.ip',
                'source_administration_find_by_ip_state_result.player_info',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2660']['source_symbols'],
                )
        self.assertIn(
            'SourceAdministrationState.source_administration_find_by_ip_state',
            ledger['N2660']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationFindByIPProof',
            ledger['N2660']['runtime_proof'],
        )
        for name in [
                'test_c08_administration_find_by_ip_registration',
                'test_all_c08_administration_find_by_ip_input_evidence_is_exact',
                'test_administration_find_by_ip_state',
                'test_reference_graph_and_actual_c08_administration_find_by_ip',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2660']['tests'])
        for symbol_name in [
                'source_administration_find_by_ip_state_input.player_infos',
                'source_administration_find_by_ip_state_input.ip',
                'source_administration_find_by_ip_state_result.player_info',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_find_by_ip_state'))
        self.assertTrue(ledger['N2660']['deferred_exprs'])

    def test_all_c08_administration_find_by_ip_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_administration_find_by_ip_state_input.player_infos',
                'source_administration_find_by_ip_state_input.ip',
                'source_administration_find_by_ip_state_result.player_info',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_find_by_ip_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2660']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_find_by_ip_state(self):
        gd_state = ADMINISTRATION_STATE.read_text(encoding='utf-8')
        # Administration.findByIP(String) (Administration.java:446-452):
        # the GD function follows the frame of the
        # C8-30 SLOT-B9 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_administration_find_by_ip_state(player_infos: Array, ip: String) -> Dictionary:', gd_state)
        self.assertIn('return {"player_info": info}', gd_state)
        self.assertIn('return {"player_info": null}', gd_state)
        self.assertLess(gd_state.index('static func source_administration_get_info_optional_state('), gd_state.index('static func source_administration_find_by_ip_state('))
        self.assertLess(gd_state.index('static func source_administration_find_by_ip_state('), gd_state.index('static func source_administration_get_whitelisted_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_find_by_ip(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationFindByIPProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_FIND_BY_IP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
