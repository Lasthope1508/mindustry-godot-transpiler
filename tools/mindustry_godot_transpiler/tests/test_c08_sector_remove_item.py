import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorRemoveItemProof.gd'

PROOF_KEYS = ['sector_remove_item_info_removes', 'sector_remove_item_played_core_removes', 'sector_remove_item_negative_amount_adds', 'sector_remove_item_seq_shape', 'sector_remove_item_no_base_noop', 'sector_remove_item_played_no_core_noop', 'sector_remove_item_info_check_negative', 'sector_remove_item_zero_amount_still_saves']

EXPECTED_EXPRS = ['    public void removeItem(Item item, int amount){', '        ItemSeq seq = new ItemSeq();', '        seq.add(item, -amount);', '        addItems(seq);', 'public class Sector{']

INPUT_SYMBOLS = ['source_sector_remove_item_input.is_being_played', 'source_sector_remove_item_input.has_base', 'source_sector_remove_item_input.core_present', 'source_sector_remove_item_input.core_values', 'source_sector_remove_item_input.core_total', 'source_sector_remove_item_input.storage_capacity', 'source_sector_remove_item_input.info_values', 'source_sector_remove_item_input.info_total', 'source_sector_remove_item_input.info_storage_capacity', 'source_sector_remove_item_input.item_id', 'source_sector_remove_item_input.amount', 'source_sector_remove_item_input.item_count', 'source_sector_remove_item_result.seq', 'source_sector_remove_item_result.core_values', 'source_sector_remove_item_result.core_total', 'source_sector_remove_item_result.info_values', 'source_sector_remove_item_result.info_total', 'source_sector_remove_item_result.save_info']


class C08SectorRemoveItemTests(unittest.TestCase):
    def test_c08_sector_remove_item_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.removeItem(Item, int)', ledger['N2685']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2685']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_remove_item_state', ledger['N2685']['godot_owner'])
        self.assertIn('/root/C08SectorRemoveItemProof', ledger['N2685']['runtime_proof'])
        for name in ['test_c08_sector_remove_item_registration', 'test_all_c08_sector_remove_item_input_evidence_is_exact', 'test_sector_remove_item_state', 'test_reference_graph_and_actual_c08_sector_remove_item']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2685']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_remove_item_state'))
        self.assertTrue(ledger['N2685']['deferred_exprs'])

    def test_all_c08_sector_remove_item_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_remove_item_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2685']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_remove_item_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_remove_items_state('), state_text.index('static func source_sector_remove_item_state('))
        self.assertLess(state_text.index('static func source_sector_remove_item_state('), state_text.index('static func source_sector_add_items_state('))
        self.assertIn('static func source_sector_remove_item_state(is_being_played: bool, has_base: bool, core_present: bool, core_values: Array, core_total: int, storage_capacity: int, info_values: Array, info_total: int, info_storage_capacity: int, item_id: int, amount: int, item_count: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_remove_item(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorRemoveItemProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_REMOVE_ITEM_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
