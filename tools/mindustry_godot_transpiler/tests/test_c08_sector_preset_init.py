import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorPresetInitProof.gd'

PROOF_KEYS = ['sector_preset_init_assigns_each', 'sector_preset_init_empty_list', 'sector_preset_init_order_kept', 'sector_preset_init_duplicates_kept', 'sector_preset_init_null_sector', 'sector_preset_init_input_not_mutated', 'sector_preset_init_result_keys', 'sector_preset_init_deterministic']

EXPECTED_EXPRS = ['    public void init(){', '        super.init();', '        for(var other : shieldSectors){', '            other.shieldTarget = sector;', 'public class SectorPreset extends UnlockableContent{']

INPUT_SYMBOLS = ['source_sector_preset_init_input.shield_sectors', 'source_sector_preset_init_input.sector', 'source_sector_preset_init_result.shield_targets']


class C08SectorPresetInitTests(unittest.TestCase):
    def test_c08_sector_preset_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorPreset.init()', ledger['N2688']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2688']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_preset_init_state', ledger['N2688']['godot_owner'])
        self.assertIn('/root/C08SectorPresetInitProof', ledger['N2688']['runtime_proof'])
        for name in ['test_c08_sector_preset_init_registration', 'test_all_c08_sector_preset_init_input_evidence_is_exact', 'test_sector_preset_init_state', 'test_reference_graph_and_actual_c08_sector_preset_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2688']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_init_state'))
        self.assertTrue(ledger['N2688']['deferred_exprs'])

    def test_all_c08_sector_preset_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/SectorPreset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2688']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_preset_init_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_preset_remove_content_state('), state_text.index('static func source_sector_preset_init_state('))
        self.assertLess(state_text.index('static func source_sector_preset_init_state('), state_text.index('static func source_liquid_init_state('))
        self.assertIn('static func source_sector_preset_init_state(shield_sectors: Array, sector: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_preset_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorPresetInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_PRESET_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
