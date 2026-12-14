import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorPresetLoadIconProof.gd'

PROOF_KEYS = ['sector_preset_load_icon_key_built', 'sector_preset_load_icon_both_same', 'sector_preset_load_icon_ops_single', 'sector_preset_load_icon_no_terrain_keeps_ui', 'sector_preset_load_icon_no_terrain_keeps_full', 'sector_preset_load_icon_no_terrain_no_ops', 'sector_preset_load_icon_name_verbatim', 'sector_preset_load_icon_result_keys']

EXPECTED_EXPRS = ['    public void loadIcon(){', '        if(Icon.terrain != null){', '            uiIcon = fullIcon = Core.atlas.find("sector-" + name, Icon.terrain.getRegion());']

INPUT_SYMBOLS = ['source_sector_preset_load_icon_state_input.terrain_present', 'source_sector_preset_load_icon_state_input.name', 'source_sector_preset_load_icon_state_input.found_icon', 'source_sector_preset_load_icon_state_input.ui_icon', 'source_sector_preset_load_icon_state_input.full_icon', 'source_sector_preset_load_icon_state_result.ui_icon', 'source_sector_preset_load_icon_state_result.full_icon', 'source_sector_preset_load_icon_state_result.ops']


class C08SectorPresetLoadIconTests(unittest.TestCase):
    def test_c08_sector_preset_load_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorPreset.loadIcon()', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_preset_load_icon_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08SectorPresetLoadIconProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_sector_preset_load_icon_registration', 'test_all_c08_sector_preset_load_icon_input_evidence_is_exact', 'test_sector_preset_load_icon_state', 'test_reference_graph_and_actual_c08_sector_preset_load_icon']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_load_icon_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_sector_preset_load_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_preset_load_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/SectorPreset.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_preset_load_icon_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_sector_preset_load_icon_state(terrain_present: bool, name: String, found_icon: Variant, ui_icon: Variant, full_icon: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_sector_preset_init_state("),
            state.index("static func source_sector_preset_load_icon_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_preset_load_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorPresetLoadIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_PRESET_LOAD_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
