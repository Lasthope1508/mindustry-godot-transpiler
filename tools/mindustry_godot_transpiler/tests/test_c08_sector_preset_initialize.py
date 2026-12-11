import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorPresetInitializeProof.gd'

PROOF_KEYS = ['sector_preset_initialize_remap_applies', 'sector_preset_initialize_generator_created_with_name', 'sector_preset_initialize_original_position', 'sector_preset_initialize_preset_called', 'sector_preset_initialize_no_warn', 'sector_preset_initialize_result_keys', 'sector_preset_initialize_planet_passthrough', 'sector_preset_initialize_deterministic']

EXPECTED_EXPRS = ['    public void initialize(Planet planet, int sector){', '        initialize(planet, sector, false);', 'public class SectorPreset extends UnlockableContent{']

INPUT_SYMBOLS = ['source_sector_preset_initialize_input.name', 'source_sector_preset_initialize_input.file_name', 'source_sector_preset_initialize_input.generator_present', 'source_sector_preset_initialize_input.planet', 'source_sector_preset_initialize_input.sector', 'source_sector_preset_initialize_input.data_presets', 'source_sector_preset_initialize_input.sectors_size', 'source_sector_preset_initialize_result.planet', 'source_sector_preset_initialize_result.generator_created', 'source_sector_preset_initialize_result.generator_file_name', 'source_sector_preset_initialize_result.original_position', 'source_sector_preset_initialize_result.sector_index', 'source_sector_preset_initialize_result.assigned_sector_index', 'source_sector_preset_initialize_result.preset_called', 'source_sector_preset_initialize_result.preset_sector_index', 'source_sector_preset_initialize_result.warn_message']


class C08SectorPresetInitializeTests(unittest.TestCase):
    def test_c08_sector_preset_initialize_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorPreset.initialize(Planet, int)', ledger['N2688']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2688']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_preset_initialize_state', ledger['N2688']['godot_owner'])
        self.assertIn('/root/C08SectorPresetInitializeProof', ledger['N2688']['runtime_proof'])
        for name in ['test_c08_sector_preset_initialize_registration', 'test_all_c08_sector_preset_initialize_input_evidence_is_exact', 'test_sector_preset_initialize_state', 'test_reference_graph_and_actual_c08_sector_preset_initialize']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2688']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_initialize_state'))
        self.assertTrue(ledger['N2688']['deferred_exprs'])

    def test_all_c08_sector_preset_initialize_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_initialize_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/SectorPreset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2688']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_preset_initialize_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unlockable_content_after_patch_state('), state_text.index('static func source_sector_preset_initialize_state('))
        self.assertLess(state_text.index('static func source_sector_preset_initialize_state('), state_text.index('static func source_sector_preset_initialize_override_state('))
        self.assertIn('static func source_sector_preset_initialize_state(name: String, file_name: Variant, generator_present: bool, planet: Variant, sector: int, data_presets: Variant, sectors_size: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_preset_initialize(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorPresetInitializeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_PRESET_INITIALIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
