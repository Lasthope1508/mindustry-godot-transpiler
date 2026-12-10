import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorRemoveItemsProof.gd'

PROOF_KEYS = ['sector_remove_items_info_removes', 'sector_remove_items_played_core_negative', 'sector_remove_items_copy_total_inconsistent', 'sector_remove_items_zero_entries_skipped', 'sector_remove_items_no_base_noop', 'sector_remove_items_played_no_core_noop', 'sector_remove_items_info_check_negative', 'sector_remove_items_input_not_mutated']

EXPECTED_EXPRS = ['    public void removeItems(ItemSeq items){', '        ItemSeq copy = items.copy();', '        copy.each((i, a) -> copy.set(i, -a));', '        addItems(copy);', 'public class Sector{']

INPUT_SYMBOLS = ['source_sector_remove_items_input.is_being_played', 'source_sector_remove_items_input.has_base', 'source_sector_remove_items_input.core_present', 'source_sector_remove_items_input.core_values', 'source_sector_remove_items_input.core_total', 'source_sector_remove_items_input.storage_capacity', 'source_sector_remove_items_input.info_values', 'source_sector_remove_items_input.info_total', 'source_sector_remove_items_input.info_storage_capacity', 'source_sector_remove_items_input.items_values', 'source_sector_remove_items_input.items_total', 'source_sector_remove_items_result.copy', 'source_sector_remove_items_result.core_values', 'source_sector_remove_items_result.core_total', 'source_sector_remove_items_result.info_values', 'source_sector_remove_items_result.info_total', 'source_sector_remove_items_result.save_info']


class C08SectorRemoveItemsTests(unittest.TestCase):
    def test_c08_sector_remove_items_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.removeItems(ItemSeq)', ledger['N2685']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2685']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_remove_items_state', ledger['N2685']['godot_owner'])
        self.assertIn('/root/C08SectorRemoveItemsProof', ledger['N2685']['runtime_proof'])
        for name in ['test_c08_sector_remove_items_registration', 'test_all_c08_sector_remove_items_input_evidence_is_exact', 'test_sector_remove_items_state', 'test_reference_graph_and_actual_c08_sector_remove_items']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2685']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_remove_items_state'))
        self.assertTrue(ledger['N2685']['deferred_exprs'])

    def test_all_c08_sector_remove_items_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_remove_items_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2685']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_remove_items_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_get_size_state('), state_text.index('static func source_sector_remove_items_state('))
        self.assertLess(state_text.index('static func source_sector_remove_items_state('), state_text.index('static func source_sector_remove_item_state('))
        self.assertIn('static func source_sector_remove_items_state(is_being_played: bool, has_base: bool, core_present: bool, core_values: Array, core_total: int, storage_capacity: int, info_values: Array, info_total: int, info_storage_capacity: int, items_values: Array, items_total: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_remove_items(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorRemoveItemsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_REMOVE_ITEMS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
