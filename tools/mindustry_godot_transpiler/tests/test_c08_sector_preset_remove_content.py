import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorPresetRemoveContentProof.gd'

PROOF_KEYS = ['sector_preset_remove_content_clears_self', 'sector_preset_remove_content_keeps_other', 'sector_preset_remove_content_no_sector', 'sector_preset_remove_content_both_false', 'sector_preset_remove_content_result_keys', 'sector_preset_remove_content_bool_type', 'sector_preset_remove_content_deterministic', 'sector_preset_remove_content_second_call']

EXPECTED_EXPRS = ['    public void removeContent(){', '        super.removeContent();', '        if(sector != null && sector.preset == this){', '            sector.preset = null;', 'public class SectorPreset extends UnlockableContent{']

INPUT_SYMBOLS = ['source_sector_preset_remove_content_input.sector_present', 'source_sector_preset_remove_content_input.sector_preset_is_self', 'source_sector_preset_remove_content_result.sector_preset_cleared']


class C08SectorPresetRemoveContentTests(unittest.TestCase):
    def test_c08_sector_preset_remove_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorPreset.removeContent()', ledger['N2688']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2688']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_preset_remove_content_state', ledger['N2688']['godot_owner'])
        self.assertIn('/root/C08SectorPresetRemoveContentProof', ledger['N2688']['runtime_proof'])
        for name in ['test_c08_sector_preset_remove_content_registration', 'test_all_c08_sector_preset_remove_content_input_evidence_is_exact', 'test_sector_preset_remove_content_state', 'test_reference_graph_and_actual_c08_sector_preset_remove_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2688']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_remove_content_state'))
        self.assertTrue(ledger['N2688']['deferred_exprs'])

    def test_all_c08_sector_preset_remove_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_remove_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/SectorPreset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2688']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_preset_remove_content_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_preset_initialize_override_state('), state_text.index('static func source_sector_preset_remove_content_state('))
        self.assertLess(state_text.index('static func source_sector_preset_remove_content_state('), state_text.index('static func source_sector_preset_init_state('))
        self.assertIn('static func source_sector_preset_remove_content_state(sector_present: bool, sector_preset_is_self: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_preset_remove_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorPresetRemoveContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_PRESET_REMOVE_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
