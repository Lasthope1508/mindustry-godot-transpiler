import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorIsShieldedProof.gd'

PROOF_KEYS = ['shielded_one_uncaptured', 'shielded_second_uncaptured', 'shielded_all_captured', 'shielded_single_captured', 'shielded_empty_size_gate', 'shielded_no_preset', 'shielded_returns_bool', 'shielded_returns_one_key_envelope']

EXPECTED_EXPRS = ['    public boolean isShielded(){', '        return preset != null && preset.shieldSectors.size > 0 && preset.shieldSectors.contains(s -> !s.isCaptured());', 'public class Sector{']

INPUT_SYMBOLS = ['source_sector_is_shielded_input.preset_present', 'source_sector_is_shielded_input.shield_sectors_size', 'source_sector_is_shielded_input.shield_sector_captured', 'source_sector_is_shielded_result.is_shielded']


class C08SectorIsShieldedTests(unittest.TestCase):
    def test_c08_sector_is_shielded_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.isShielded()', ledger['N2673']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2673']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_is_shielded_state', ledger['N2673']['godot_owner'])
        self.assertIn('/root/C08SectorIsShieldedProof', ledger['N2673']['runtime_proof'])
        for name in ['test_c08_sector_is_shielded_registration', 'test_all_c08_sector_is_shielded_input_evidence_is_exact', 'test_sector_is_shielded_state', 'test_reference_graph_and_actual_c08_sector_is_shielded']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2673']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_is_shielded_state'))
        self.assertTrue(ledger['N2673']['deferred_exprs'])

    def test_all_c08_sector_is_shielded_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_is_shielded_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2673']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_is_shielded_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_allow_launch_loadout_state'), state_text.index('static func source_sector_is_shielded_state'))
        self.assertLess(state_text.index('static func source_sector_is_shielded_state'), state_text.index('static func source_sector_is_attacked_state'))
        self.assertIn('static func source_sector_is_shielded_state(preset_present: bool, shield_sectors_size: int, shield_sector_captured: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_is_shielded(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorIsShieldedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_IS_SHIELDED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
