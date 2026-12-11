import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorLockedProof.gd'

PROOF_KEYS = ['locked_neither', 'locked_has_base', 'locked_preset_always', 'locked_preset_not_always', 'locked_game_over_no_preset', 'locked_game_over_preset_always', 'locked_returns_bool', 'locked_returns_one_key_envelope']

EXPECTED_EXPRS = ['    public boolean locked(){', '        return !unlocked();', 'public class Sector{']

INPUT_SYMBOLS = ['source_sector_locked_input.save_present', 'source_sector_locked_input.info_has_core', 'source_sector_locked_input.is_game', 'source_sector_locked_input.rules_sector_is_this', 'source_sector_locked_input.game_over', 'source_sector_locked_input.preset_present', 'source_sector_locked_input.preset_always_unlocked', 'source_sector_locked_result.locked']


class C08SectorLockedTests(unittest.TestCase):
    def test_c08_sector_locked_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.locked()', ledger['N2673']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2673']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_locked_state', ledger['N2673']['godot_owner'])
        self.assertIn('/root/C08SectorLockedProof', ledger['N2673']['runtime_proof'])
        for name in ['test_c08_sector_locked_registration', 'test_all_c08_sector_locked_input_evidence_is_exact', 'test_sector_locked_state', 'test_reference_graph_and_actual_c08_sector_locked']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2673']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_locked_state'))
        self.assertTrue(ledger['N2673']['deferred_exprs'])

    def test_all_c08_sector_locked_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_locked_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2673']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_locked_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_has_save_state'), state_text.index('static func source_sector_locked_state'))
        self.assertLess(state_text.index('static func source_sector_locked_state'), state_text.index('static func source_sector_get_light_state'))
        self.assertIn('static func source_sector_locked_state(save_present: bool, info_has_core: bool, is_game: bool, rules_sector_is_this: bool, game_over: bool, preset_present: bool, preset_always_unlocked: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_locked(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorLockedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_LOCKED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
