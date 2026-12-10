import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorIsAttackedProof.gd'

PROOF_KEYS = ['attacked_played_waves', 'attacked_played_attack_mode', 'attacked_played_quiet_ignores_save', 'attacked_unplayed_save_waves_core', 'attacked_unplayed_no_core', 'attacked_unplayed_no_save', 'attacked_returns_bool', 'attacked_returns_one_key_envelope']

EXPECTED_EXPRS = ['    public boolean isAttacked(){', '        if(isBeingPlayed()) return state.rules.waves || state.rules.attackMode;', '        return save != null && (info.waves || info.attack) && info.hasCore;', 'public class Sector{']

INPUT_SYMBOLS = ['source_sector_is_attacked_input.is_game', 'source_sector_is_attacked_input.rules_sector_is_this', 'source_sector_is_attacked_input.game_over', 'source_sector_is_attacked_input.net_is_client', 'source_sector_is_attacked_input.rules_waves', 'source_sector_is_attacked_input.rules_attack_mode', 'source_sector_is_attacked_input.save_present', 'source_sector_is_attacked_input.info_waves', 'source_sector_is_attacked_input.info_attack', 'source_sector_is_attacked_input.info_has_core', 'source_sector_is_attacked_result.is_attacked']


class C08SectorIsAttackedTests(unittest.TestCase):
    def test_c08_sector_is_attacked_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.isAttacked()', ledger['N2672']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2672']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_is_attacked_state', ledger['N2672']['godot_owner'])
        self.assertIn('/root/C08SectorIsAttackedProof', ledger['N2672']['runtime_proof'])
        for name in ['test_c08_sector_is_attacked_registration', 'test_all_c08_sector_is_attacked_input_evidence_is_exact', 'test_sector_is_attacked_state', 'test_reference_graph_and_actual_c08_sector_is_attacked']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2672']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_is_attacked_state'))
        self.assertTrue(ledger['N2672']['deferred_exprs'])

    def test_all_c08_sector_is_attacked_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_is_attacked_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2672']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_is_attacked_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_allow_launch_loadout_state'), state_text.index('static func source_sector_is_attacked_state'))
        self.assertLess(state_text.index('static func source_sector_is_attacked_state'), state_text.index('static func source_sector_has_base_state'))
        self.assertIn('static func source_sector_is_attacked_state(is_game: bool, rules_sector_is_this: bool, game_over: bool, net_is_client: bool, rules_waves: bool, rules_attack_mode: bool, save_present: bool, info_waves: bool, info_attack: bool, info_has_core: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_is_attacked(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorIsAttackedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_IS_ATTACKED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
