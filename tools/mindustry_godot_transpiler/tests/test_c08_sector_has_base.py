import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorHasBaseProof.gd'

PROOF_KEYS = ['has_base_save_core_not_playing', 'has_base_no_save', 'has_base_no_core', 'has_base_game_over_this_sector', 'has_base_playing_not_game_over', 'has_base_game_over_other_sector', 'has_base_returns_bool', 'has_base_returns_one_key_envelope']

EXPECTED_EXPRS = ['    public boolean hasBase(){', '        return save != null && info.hasCore && !(Vars.state.isGame() && Vars.state.rules.sector == this && state.gameOver);', 'public class Sector{']

INPUT_SYMBOLS = ['source_sector_has_base_input.save_present', 'source_sector_has_base_input.info_has_core', 'source_sector_has_base_input.is_game', 'source_sector_has_base_input.rules_sector_is_this', 'source_sector_has_base_input.game_over', 'source_sector_has_base_result.has_base']


class C08SectorHasBaseTests(unittest.TestCase):
    def test_c08_sector_has_base_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.hasBase()', ledger['N2672']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2672']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_has_base_state', ledger['N2672']['godot_owner'])
        self.assertIn('/root/C08SectorHasBaseProof', ledger['N2672']['runtime_proof'])
        for name in ['test_c08_sector_has_base_registration', 'test_all_c08_sector_has_base_input_evidence_is_exact', 'test_sector_has_base_state', 'test_reference_graph_and_actual_c08_sector_has_base']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2672']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_has_base_state'))
        self.assertTrue(ledger['N2672']['deferred_exprs'])

    def test_all_c08_sector_has_base_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_has_base_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2672']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_has_base_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_is_attacked_state'), state_text.index('static func source_sector_has_base_state'))
        self.assertLess(state_text.index('static func source_sector_has_base_state'), state_text.index('static func source_sector_is_frozen_state'))
        self.assertIn('static func source_sector_has_base_state(save_present: bool, info_has_core: bool, is_game: bool, rules_sector_is_this: bool, game_over: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_has_base(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorHasBaseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_HAS_BASE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
