import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorItemsProof.gd'

PROOF_KEYS = ['items_played_core_values', 'items_played_core_total', 'items_played_no_core_empty', 'items_unplayed_info_values', 'items_unplayed_ignores_core', 'items_fresh_copy', 'items_returns_dictionary', 'items_returns_one_key_envelope']

EXPECTED_EXPRS = ['    public ItemSeq items(){', '        ItemSeq count = new ItemSeq();', '        if(isBeingPlayed()){', '            if(state.rules.defaultTeam.core() != null) count.add(state.rules.defaultTeam.items());', '        }else{', '            count.add(info.items);', '        return count;', 'public class Sector{']

INPUT_SYMBOLS = ['source_sector_items_input.is_game', 'source_sector_items_input.rules_sector_is_this', 'source_sector_items_input.game_over', 'source_sector_items_input.net_is_client', 'source_sector_items_input.core_present', 'source_sector_items_input.core_values', 'source_sector_items_input.info_values', 'source_sector_items_input.item_count', 'source_sector_items_result.items']


class C08SectorItemsTests(unittest.TestCase):
    def test_c08_sector_items_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.items()', ledger['N2673']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2673']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_items_state', ledger['N2673']['godot_owner'])
        self.assertIn('/root/C08SectorItemsProof', ledger['N2673']['runtime_proof'])
        for name in ['test_c08_sector_items_registration', 'test_all_c08_sector_items_input_evidence_is_exact', 'test_sector_items_state', 'test_reference_graph_and_actual_c08_sector_items']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2673']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_items_state'))
        self.assertTrue(ledger['N2673']['deferred_exprs'])

    def test_all_c08_sector_items_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_items_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2673']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_items_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_get_size_state'), state_text.index('static func source_sector_items_state'))
        self.assertLess(state_text.index('static func source_sector_items_state'), state_text.index('static func source_sector_to_string_state'))
        self.assertIn('static func source_sector_items_state(is_game: bool, rules_sector_is_this: bool, game_over: bool, net_is_client: bool, core_present: bool, core_values: Array, info_values: Array, item_count: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_items(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorItemsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_ITEMS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
