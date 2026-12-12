import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoHandleItemExportProof.gd'

PROOF_KEYS = ['export_creates_entry_appended_last', 'export_existing_not_duplicated', 'export_counter_float32_narrowed', 'export_input_not_mutated', 'export_zero_amount_creates', 'export_large_amount_float32', 'export_mean_loaded_untouched', 'export_two_keys']

EXPECTED_EXPRS = ['    public void handleItemExport(Item item, int amount){', '        export.get(item, ExportStat::new).counter += amount;', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_handle_item_export_input.export', 'source_sector_info_handle_item_export_input.item_id', 'source_sector_info_handle_item_export_input.amount', 'source_sector_info_handle_item_export_result.export', 'source_sector_info_handle_item_export_result.throws']


class C08SectorInfoHandleItemExportTests(unittest.TestCase):
    def test_c08_sector_info_handle_item_export_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorInfo.handleItemExport(Item, int)', ledger['N2716']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2716']['source_symbols'])
        self.assertIn('SourceSectorInfoState.source_sector_info_handle_item_export_state', ledger['N2716']['godot_owner'])
        self.assertIn('/root/C08SectorInfoHandleItemExportProof', ledger['N2716']['runtime_proof'])
        for name in ['test_c08_sector_info_handle_item_export_registration', 'test_all_c08_sector_info_handle_item_export_input_evidence_is_exact', 'test_sector_info_handle_item_export_state', 'test_reference_graph_and_actual_c08_sector_info_handle_item_export']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2716']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_handle_item_export_state'))
        self.assertTrue(ledger['N2716']['deferred_exprs'])

    def test_all_c08_sector_info_handle_item_export_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_handle_item_export_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2716']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_handle_item_export_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_info_handle_item_export_stack_state('), state_text.index('static func source_sector_info_handle_item_export_state('))
        self.assertLess(state_text.index('static func source_sector_info_handle_item_export_state('), state_text.index('static func source_sector_info_handle_item_import_state('))
        self.assertIn('static func source_sector_info_handle_item_export_state(export: Array, item_id: int, amount: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_handle_item_export(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoHandleItemExportProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_HANDLE_ITEM_EXPORT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
